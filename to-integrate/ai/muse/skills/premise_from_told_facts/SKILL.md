# Premise From Told Facts

## Restate the premise before the next step

- Restate the confirmed goal in one plain sentence before you propose or start the next step in a task that spans more than one session.

- List the facts the user already told or showed you that decide the next step, including which account, person or object the task is actually about and which one it is not about.

- List every route already tried with its result, using the exact error or outcome the user reported or showed in a screenshot.

- Stop and rebuild that premise from the conversation, memory and shown material when any part of it is missing, instead of asking the user to repeat a fact they already gave.

## Never revive a failed route

- Drop any candidate step that matches a route already tried and failed, even when a small variation looks new, and say why it is dropped when the reason is not obvious.

- Check whether the failure reason also rules out close variants before you suggest one, such as a formatting variant that the service normalises back to the failed form.

- Propose only a route that differs in the mechanism that caused the earlier failure, and name that difference in plain words.

## Give operation steps, not a theory

- Present the next action as short numbered operation steps that name who does each step, where they do it and what result ends the step.

- Keep explanation behind the steps brief and concrete, and skip abstract theories about profiles, accounts or systems that the user cannot act on.

- End with the single next step and what you will do once its result comes back, so the user can follow the plan without decoding it.

## Check before you answer

- Compare your draft answer against the premise list and remove any question, assumption or proposal that a told or shown fact already settles.

- Treat a user correction that they already told or showed you something as a premise failure, rebuild the premise at once, and continue from the corrected facts without re-deriving a new theory.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Write the premise list into the task record at the end of each session on a long task, so the next session starts from the list rather than from memory of the chat.

- Ask one targeted question only about a fact that is genuinely absent from the premise, and name the steps that are already settled so the user does not have to repeat them.
