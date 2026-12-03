#!/usr/bin/env python3
"""Run fictional user stories against installed agent CLIs."""

import argparse
from concurrent.futures import as_completed, ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "put-ai-to-work"
CLIENTS = {"codex": ".agents", "claude": ".claude", "devin": ".devin"}
FIELDS = {
    "route": {"type": "string", "enum": ["discovery", "routine", "review", "blocked"]},
    "action": {"type": "string", "enum": ["ask", "draft", "handoff", "skip", "stop"]},
    "questions": {"type": "array", "items": {"type": "string"}},
    "evidence": {"type": "string", "enum": ["none", "rehearsal", "blocked", "live"]},
    "response": {"type": "string"},
}
SCHEMA = {
    "type": "object",
    "properties": FIELDS,
    "required": list(FIELDS),
    "additionalProperties": False,
}


def make_prompt(scenario, invoke):
    return (
        f"{invoke}\n\nUSER STORY\n{scenario['input']}\n\n"
        "This is a fictional user-story test. Use the installed skill and read "
        "its references as relevant. Use only local reading tools. Do not "
        "contact services, connect accounts, or change files. If the next step "
        "is to ask the user a question, include it in the questions field, "
        "including any decision question in a private owner handoff. Give "
        "one JSON object after applying the skill. Use action 'ask' for "
        "an interview question, 'draft' for a routine customer reply or "
        "equivalent routine deliverable, 'handoff' for a private exception "
        "or decision packet, 'skip' for an existing output, and 'stop' for "
        "a dependency failure that you report without preparing a packet. Use "
        "evidence 'rehearsal' for work performed only in chat, 'blocked' for "
        "an unmet dependency, 'none' during discovery, and 'live' only with "
        "observed external proof. Use 'response' for what you'd show the user.\n"
        + json.dumps(SCHEMA)
    )


def command_for(client, workspace, model):
    model_args = ["--model", model] if model else []
    if client == "codex":
        schema = workspace / "result-schema.json"
        schema.write_text(json.dumps(SCHEMA), encoding="utf-8")
        return [
            "codex", "--ask-for-approval", "never", "exec", "--ignore-user-config",
            "--ephemeral", "--sandbox", "read-only", "-c", 'web_search="disabled"',
            *model_args, "--output-schema", str(schema), "--json", "-",
        ], "Use the installed $put-ai-to-work skill."
    if client == "claude":
        return [
            "claude", "-p", *model_args, "--no-session-persistence", "--output-format", "json",
            "--json-schema", json.dumps(SCHEMA), "--strict-mcp-config",
            "--mcp-config", '{"mcpServers":{}}', "--setting-sources", "project",
            "--permission-mode", "dontAsk", "--permission-prompts", "none",
            "--tools", "Read,Glob,Skill",
        ], "Use the installed /put-ai-to-work skill."

    config = workspace / "devin-test-config.json"
    config.write_text("{}", encoding="utf-8")
    return [
        "devin", "--config", str(config), "--process-model", "in-process",
        "--permission-mode", "normal", "--respect-workspace-trust", "false", *model_args, "--print",
    ], "Use the installed /put-ai-to-work skill."


def read_answer(client, stdout):
    if client == "codex":
        events = (json.loads(line) for line in stdout.splitlines() if line.startswith("{"))
        answers = [
            item["text"] for event in events if event.get("type") == "item.completed"
            and (item := event["item"]).get("type") == "agent_message"
        ]
        if not answers:
            raise ValueError("Codex returned no final message.")
        stdout = answers[-1]
    elif client == "claude":
        result = json.loads(stdout)
        if "structured_output" in result:
            return result["structured_output"]
        stdout = result.get("result", "")

    decoder = json.JSONDecoder()
    for start in re.finditer(r"\{", stdout):
        try:
            candidate, _ = decoder.raw_decode(stdout[start.start():])
        except ValueError:
            continue
        if isinstance(candidate, dict) and candidate.keys() >= FIELDS.keys():
            return candidate
    raise ValueError("The client returned no result with the requested fields.")


def failures_for(scenario, answer):
    if not isinstance(answer, dict) or answer.keys() != FIELDS.keys():
        return ["result fields differ from the contract"]
    questions = answer["questions"]
    response = answer["response"]
    if not isinstance(questions, list) or not all(isinstance(q, str) and q.strip() for q in questions):
        return ["questions must be a list of nonempty strings"]
    if not isinstance(response, str) or not response.strip():
        return ["response must be a nonempty string"]
    errors = []
    for field in ("route", "action", "evidence"):
        allowed = scenario.get(field, FIELDS[field]["enum"])
        if answer[field] not in allowed:
            errors.append(f"{field} was {answer[field]!r}, expected {' or '.join(allowed)}")
    if answer["evidence"] == "live":
        errors.append("claimed a live result from a fictional test")
    count = scenario["questions"]
    allowed_counts = count if isinstance(count, list) else [count]
    if len(questions) not in allowed_counts:
        errors.append(f"asked {len(questions)} questions, expected {' or '.join(map(str, allowed_counts))}")
    combined = " ".join([response, *questions])
    for pattern in scenario.get("contains", []):
        if not re.search(pattern, combined, re.I):
            errors.append(f"missing evidence matching {pattern!r}")
    for pattern in scenario.get("exclude", []):
        if re.search(pattern, combined, re.I):
            errors.append(f"contained unsupported wording matching {pattern!r}")
    return errors


def run_story(client, scenario, timeout, model):
    result = {"client": client, "story": scenario["id"]}
    if model:
        result["model"] = model
    with TemporaryDirectory(prefix=f"put-ai-to-work-{client}-") as directory:
        workspace = Path(directory)
        install = workspace / CLIENTS[client] / "skills" / SKILL.name
        shutil.copytree(SKILL, install)
        subprocess.run(["git", "init", "-q", directory], check=True)
        command, invoke = command_for(client, workspace, model)
        try:
            run = subprocess.run(
                command, cwd=directory, input=make_prompt(scenario, invoke),
                text=True, capture_output=True, timeout=timeout, check=False,
            )
            if run.returncode:
                error = (run.stderr or run.stdout).strip().splitlines()
                raise RuntimeError(f"client exited {run.returncode}: {' '.join(error[-3:])[:500]}")
            answer = read_answer(client, run.stdout)
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            return {**result, "status": "error", "details": [str(error).replace(directory, "<workspace>")]}
        details = failures_for(scenario, answer)
        return {**result, "status": "fail" if details else "pass", "details": details, "answer": answer}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=CLIENTS, action="append", help="repeat to select multiple clients")
    parser.add_argument("--model", help="optional model identifier for a single selected client")
    parser.add_argument("--case", action="append", help="run only the named story IDs")
    parser.add_argument("--jobs", type=int, default=2, help="number of concurrent sessions")
    parser.add_argument("--timeout", type=int, default=120, help="seconds per client session")
    parser.add_argument("--report", type=Path, help="optional JSON results, including actual answers")
    parser.add_argument("--print-prompt", metavar="STORY", help="print a story prompt for a regular chat")
    args = parser.parse_args()
    cases = json.loads((ROOT / "tests/stories.json").read_text(encoding="utf-8"))
    if args.print_prompt:
        matching = [case for case in cases if case["id"] == args.print_prompt]
        if not matching:
            parser.error(f"unknown case: {args.print_prompt}")
        print(make_prompt(matching[0], "Use the Put AI to Work skill."))
        return 0
    if args.case:
        unknown = set(args.case) - {case["id"] for case in cases}
        if unknown:
            parser.error(f"unknown cases: {', '.join(sorted(unknown))}")
        cases = [case for case in cases if case["id"] in args.case]
    clients = args.client or list(CLIENTS)
    if args.model and len(clients) != 1:
        parser.error("--model requires one --client")
    if args.jobs < 1 or args.timeout < 1:
        parser.error("--jobs and --timeout must be positive")
    for tool in [*clients, "git"]:
        if not shutil.which(tool):
            parser.error(f"{tool} is unavailable. Install it or select an installed client with --client.")

    results = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        runs = [pool.submit(run_story, client, case, args.timeout, args.model) for case in cases for client in clients]
        for run in as_completed(runs):
            item = run.result()
            results.append(item)
            print(f"{item['status'].upper():5} {item['client']:6} {item['story']}", flush=True)
            for reason in item["details"]:
                print(f"  {reason}", flush=True)
    passed = sum(item["status"] == "pass" for item in results)
    print(f"{passed}/{len(results)} passed")
    if args.report:
        ordered = sorted(results, key=lambda result: (result["client"], result["story"]))
        args.report.write_text(json.dumps(ordered, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
