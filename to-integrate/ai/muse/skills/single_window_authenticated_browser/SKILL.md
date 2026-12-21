# Single Window Authenticated Browser Work

## Plan the single window

- Put sign-in and every step that needs that sign-in into one `browser.browse` task from the start.

- Continue an existing signed-in browser task with its `task_id` instead of starting a new window for the same work.

- Choose the desktop viewport for the task and keep that viewport for the whole task.

- List the account, the pages to open and the result to verify before the first sign-in attempt.

## Sign in and verify live state

- Check the live sign-in state in the current window before you say a session is open or a task is ready.

- Read the signed-in account name or page state after sign-in and keep it with the task record.

- Verify the finished action on the live page before you report it as done.

- Report a closed window, a lost session or an unverified action as not done and name what you checked.

## Retrieve email codes safely

- Find the sign-in email with the Gmail connector and open its link in a new tab in the same browser task when the email carries a link instead of a code.

- Read the code from the opened page and enter that code in the sign-in field.

- Never paste the email link itself into a field that asks for a verification code.

- Ask the user to tap a verification number shown on their phone instead of displaying that number in plain text.

## Stop on rate limits

- Stop repeated sign-in attempts as soon as the site shows a rate limit or too many attempts message.

- Tell the user in the main chat that the limit was hit, what work is paused and what to try next.

- Ask the user to take over a human verification check in the same window when automated clicks loop on that check.

- Resume the paused work in the original signed-in window once the limit lifts and verify the state again before continuing.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for finding the sign-in email and opening its verification link.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a connector or official API for the service when it can complete the read or action without a browser sign-in.

- Ask the user to complete a human check in the same window and then continue the task there without a new sign-in.
