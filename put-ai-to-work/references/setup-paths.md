# Setup paths

Choose the tool after identifying the user's source, desired trigger, and
approved action. Check the current official documentation for their plan and
workspace when the setup depends on a specific feature. Record the source
location, review destination, and what permission the task needs.

Keep task instructions portable. Map the agreed trigger, source and actions
onto each host's actual tools. Check whether the host can save the task, run
the trigger and perform each action independently. If a host lacks one of
these capabilities, retain the agreed policy and ask before changing the
trigger or delegated action.

## Claude on the web with Gmail and Google Drive

This is the workshop's worked example. The email supplies the input. The user
starts the first run on demand, and the saved schedule starts later runs.

1. Verify the connected Gmail account and read the agreed policy. If the
   user picked a Google Doc, open its private link through Drive and confirm
   a rule from it. If a connection is missing, direct the user to the exact
   connector in **Customize → Connectors**, then continue when it is ready.
2. In unified Claude, start native scheduled task creation in the current
   conversation using the agreed instructions, cadence and approval mode.
   In Cowork, use **Scheduled → New task → Create with Claude**. If the creation action is
   unavailable in the current chat, hand over the exact name, cadence,
   approval mode and instructions for **Scheduled → New task → Set up
   manually**. For a draft-only rehearsal, explicitly request both **Only
   when run manually** for frequency and **Manual** for permissions. Claude
   can propose Auto permissions even for a manual-only task. Review both
   fields before accepting **Schedule** or **Save** in Claude.
3. Verify the task in **Scheduled**. Check its cadence and, for a recurring
   task, its next run. Use **Run now** with the agreed test threads. Use
   existing test emails when supplied. Verify the Gmail draft and the private
   decisions in the run. For a draft-only test, the authorized Gmail write
   is saving a draft.

For live use, Gmail supports drafts, replies with approval, and replies
without a per-message click when the task mode and connector policy permit.
Use the agreed reply authority and approval mode. If sending is disallowed,
ask before changing the workflow action to drafting. If the scheduler or
connector is unavailable, finish a rehearsal with the inputs the user
provides and identify which live step remains.

[Claude scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) · [Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Gmail draft tools](https://claude.com/connectors/gmail)

## ChatGPT on web or mobile with a supported arrival event

For a Gmail arrival on an eligible account, connect Gmail. Ask ChatGPT to
create an event-triggered task for new Gmail messages with a unique test
subject. Give it the approved source it can open and the required review
output. Open **Scheduled** to confirm the trigger and inspect the run after
sending a self-addressed test email. Verify the output in the intended
destination. Gmail, Slack, and GitHub triggers depend on plan and workspace
access.

[ChatGPT app-event triggers](https://learn.chatgpt.com/docs/automations#trigger-tasks-from-app-events)

## Codex desktop with a local project

For a scheduled check of local data, put the approved source and fictional
inputs in a folder the project can read. Create a scheduled task against that
project with the review destination and schedule. Keep the machine and app
running for local work. Test in chat first, then inspect findings in
**Scheduled**. Use a separate event receiver if the task must start on an
arrival and the selected surface has no trigger for it.

[Codex scheduled tasks](https://learn.chatgpt.com/docs/automations?surface=app)

## Another tool or channel

Keep the workflow brief the user agreed to. Check whether their tool supports
the required trigger, source, action, and review destination. Explain the
smallest verified route. If an arrival matters and the tool cannot receive it
directly, offer a supported connector or webhook, or agree to a scheduled
check with the user before switching. An MCP tool can expose approved data or
an action to an agent when an existing connection falls short.
