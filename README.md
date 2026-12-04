# Put AI to Work

A guided exercise for handing one recurring decision to an AI agent. Bring
one task from a real day at work. The skill interviews you, helps you build
the assignment, sets it up using the host's available tools, and helps you
verify that it ran.

**[Download the skill ZIP](downloads/put-ai-to-work.zip?raw=true)** · **[Open the copy-paste prompt](https://raw.githubusercontent.com/William-Hill/put-ai-to-work/main/start-here.txt)**

## Start in any AI tool

Open the plain-text prompt above, copy all of it, and paste it into Claude,
Codex, Cursor, Devin, or your preferred agent. You don't need to clone this
repository or sign in to GitHub. The prompt asks your tool to install the skill
if it can, or guide you through the same interview in chat. The workflow uses
the source and trigger your tool supports.

## Start in Claude

1. Download the ZIP.
2. In Claude, open **Customize → Skills**, then choose **Upload a skill**.
   Enable **Create and edit files** under Settings → Capabilities if needed.
3. Start a chat and paste:

   > Use the Put AI to Work skill. Interview me about one recurring decision, then set up and test the workflow in Claude.

Uploading a skill and using scheduled tasks are separate capabilities.
Availability for scheduled tasks and connectors depends on the account.
[Claude skill installation](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Start in Codex

Unzip the download. Copy the inner `put-ai-to-work` folder into the
`.agents/skills/` folder of your project, or into `~/.agents/skills/` for
personal use. Open Codex in the project and invoke `$put-ai-to-work` with
the same request. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills)

You can also open [SKILL.md](put-ai-to-work/SKILL.md) and paste it into an
ordinary chat. When prompted for a setup path or worked example, share
the corresponding [reference](put-ai-to-work/references/) with the chat.

## Start in Devin

Unzip the download into your project's `.devin/skills/` directory so that
`.devin/skills/put-ai-to-work/SKILL.md` exists. Start Devin Local from that
project and ask it to use the `put-ai-to-work` skill. Run `devin skills list`
if you want to check that the CLI found it. [Devin skill locations](https://docs.devin.ai/cli/extensibility/skills/overview)

## Run the workshop yourself

Bring one decision you make frequently and one source that settles the
ordinary case, such as a price list, policy, spreadsheet, or checklist.
If the process lives in your head, the skill helps you write it down.

Choose a test that shows whether your workflow does what you need. In Nia's
pepper sauce inbox, a customer can ask
for the price in their own words. The approved price list still settles
the answer. Add “Can I pay next month?” and the agent prepares the facts
and asks Nia to decide the terms.

You leave with a reusable task, a source, a stop rule, and a way to check
the result. When your host supports the workflow, the skill prepares the task
and shows how to run it on demand. If you use another host,
carry over the same decision policy and choose the trigger and actions it
supports. [Worked example and worksheet](put-ai-to-work/references/rehearsal.md)

## How this fits with Plan Mode

Plan Mode is a way to explore and agree on an approach before proceeding.
This skill supplies a guided interview and a test based on your own work.
Use it in ordinary chat, or use it during planning
and continue into the setup when you're ready.
[Claude Code Plan Mode](https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode) · [Codex commands](https://learn.chatgpt.com/docs/developer-commands)

## Run the user-story tests

The [stories](tests/stories.json) cover the first interview question, a
paraphrased routine request, mixed intent, a missing source, an unavailable
arrival trigger, scheduled and manual runs, verification against the user's
own work, a repeated event, a wholesale tradeoff, a calendar choice, and an
email that tries to change the owner's rules.

Use Python 3.10+, Git, and the signed-in CLI clients you want to test. The
runner installs the skill in a temporary project for each story, uses
fictional inputs, and checks the route, action, questions, and output.

```bash
python3 tests/run.py
python3 tests/run.py --client claude --case mixed-price-and-credit
python3 tests/run.py --client codex --client devin --report results.json
```

With a single `--client`, add `--model` to test a different model available
in that client.

For Claude on the web or another chat, upload the skill or share its text and
references, then copy a story prompt into that chat:

```bash
python3 tests/run.py --print-prompt mixed-price-and-credit
```

The automated checks cover behavior on supplied examples. Use the
[worked rehearsal](put-ai-to-work/references/rehearsal.md) to verify any live
inbox, schedule, draft, or connector separately.

## Credits

The one-question-at-a-time interview is inspired by Matt Pocock's
[`grill-me` and `grilling` skills](https://github.com/mattpocock/skills).
This workshop skill is maintained as a standalone set of instructions and
references.
