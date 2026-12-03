# Put AI to Work

A guided exercise for handing one recurring decision to an AI agent. Bring
one task from a real day at work. The skill interviews you, helps you build
the assignment, and walks you through testing it.

**[Download the skill ZIP](downloads/put-ai-to-work.zip?raw=true)**

## Start in Claude

1. Download the ZIP.
2. In Claude, open **Customize → Skills**, then choose **Upload a skill**.
   Enable **Create and edit files** under Settings → Capabilities if needed.
3. Start a chat and paste:

   > Use the Put AI to Work skill. Help me delegate one decision I make over and over.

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

## Run the workshop yourself

Bring one decision you make frequently and one source that settles the
ordinary case, such as a price list, policy, spreadsheet, or checklist.
If the process lives in your head, the skill helps you write it down.

Start with two examples. In Nia's pepper sauce inbox, a customer can ask
for the price in their own words. The approved price list still settles
the answer. Add “Can I pay next month?” and the agent prepares the facts
and asks Nia to decide the terms. You then apply the same test to your work.

You leave with a reusable task prompt, a source, a stop rule, and evidence
from both tests. If supported, you can set up the task in your own tool and
check the result there. [Worked example and worksheet](put-ai-to-work/references/rehearsal.md)

## How this fits with Plan Mode

Plan Mode is a way to explore and agree on an approach before proceeding.
This skill supplies a specific interview and a two-case test for delegating
a recurring decision. Use it in ordinary chat, or use it during planning
and continue into the setup when you're ready.
[Claude Code Plan Mode](https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode) · [Codex commands](https://learn.chatgpt.com/docs/developer-commands)

The one-question-at-a-time interview is inspired by Matt Pocock's
[`grill-me` and `grilling` skills](https://github.com/mattpocock/skills).
This workshop skill is maintained as a standalone set of instructions and
references.
