# Verbatim Browser Extraction

## Confirm the verbatim scope first

- Ask which replies, code blocks or sections count as in scope before you start copying, and keep that list visible while you work.

- Treat a request for copy and paste as a request for exact text, and do not summarise, retype from memory or tidy wording, formatting or citations.

- Keep the source page open in the same browser task until the extraction is checked, and do not claim the text is complete until you have checked it.

## Capture the text without truncation

- Use the page copy button for each code block or reply when the page offers one, and test whether the browser can return the copied text before you rely on it.

- Widen the rendered view and hide sidebars when long lines end off screen, and read each line to its end before you record it.

- Compare the captured text line by line with the rendered source when the text is long, and re-read any line that looks cut short.

- Keep line breaks, blank lines, keys, values and order exactly as shown, and reformat only when the user asked for reformatting.

## Mark gaps and never complete them

- Mark any part you could not read with [...] in place, and list those gaps at the end of the file.

- Leave a citation exactly as shown when its full form is not visible, and do not complete it from a prefix or from a guess.

- Say plainly which capture method you used, such as copy button text, widened screen reading or another route, and say when clipboard text could not be retrieved.

- Check the saved file again after you write it, and report the file name, location and any remaining gaps to the user.

## Available connectors

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for finding the folder and saving the extracted file.

- [Google Docs](/opt/hatch/connectors/google_docs/CONNECTOR.md) for reading or editing the extracted text in a document.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a downloadable export or an original file when the browser view keeps truncating long lines.

- Split a long extraction into smaller checked parts when one pass is too long to verify line by line.
