# Setup paths

Choose the tool after identifying the user's source, desired trigger, and
approved action. Check the current official documentation for their plan and
workspace when the setup depends on a specific feature. Record the source
location, review destination, and what permission the task needs.

## Claude on the web with Gmail and Google Drive

This is the workshop's worked example. The email supplies the input. The user
starts the first run on demand, and the saved schedule starts later runs.

1. Make a Google Doc containing two approved facts or policies and one decision
   the owner keeps. Copy the private link.
2. In Claude, connect Gmail and Google Drive under **Customize → Connectors**.
   In an ordinary chat, ask Claude to open the linked Doc and quote one fact.
   Confirm that it found the intended account and file.
3. Open **Scheduled → New task**. Choose **Set up manually** if offered, or ask
   Claude in chat to create a scheduled task and review the proposed settings.
   Use the task in [Two-case rehearsal](rehearsal.md), fill in the Doc link,
   and choose a cadence. Check the saved next run.
4. Send the two workshop emails to your own test inbox in separate threads.
   Run the saved task on demand from **Scheduled**. Check Gmail Drafts and the
   Claude run. Approve only the draft action if the connector prompts.

Claude's Gmail connector exposes draft creation. An unavailable connector,
workspace restriction, or ineligible plan may limit the exercise to a chat
rehearsal. For that path, paste the approved rules and the two fictional
messages into chat and ask for both outcomes.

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
