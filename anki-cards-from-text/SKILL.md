# Make Anki cards from article text

## Route the input first

- Send book page photos to `local_photo_to_anki` and WeRead highlights to `local_weread_anki`. Those inputs keep their own seven field pipe format.

- Use this skill for a pasted article passage, quote, or sentence the user wants to remember. Do not improvise a new format for that case.

## Write the cards

- Write every card in simplified Chinese, the standing default. Keep the original English sentence on the back when the source is English, so the wording stays checkable. When the user asks for a bilingual batch, for that batch only and not as a new default, put the Chinese question then the English question on the front, and the Chinese answer then the English answer on the back, separated by `<br>`. The card template script downgrades a line to smaller grey English styling only when the line contains no Chinese characters and at least three English words, so always put Chinese and English on separate `<br>` lines and never mix them on one line if the English should read as secondary. A short English fragment under three words stays at main size, which is fine.

- When the user likes an article and wants its content extracted into Anki, extract generously along the article's main line. The user's words for this density are "要多提炼一些文章内容到anki".

- Give the article's pivot sentence its own card with the sentence verbatim when the article turns on one quotable line. A concept card covering the same idea does not replace it, and the user may ask for that exact sentence by name.

- Give one card one point. Split a passage with several claims into several cards instead of blanking everything in one card.

- Put a concrete question on the front. Wrap the term or number to recall in `<u>` tags and keep the rest of the front understandable without this conversation.

- Put the answer first on the back, then one short example or context line when it helps, then the original sentence. Mark the key term with `<b>` tags on the back, wrapping a short phrase only and never a whole sentence. Since the 2026-12-24 card-style template, long highlighted segments wrap instead of overflowing, so this is now a readability rule rather than a layout constraint; a whole-sentence highlight still buries the point. Wrap the trailing English original sentence in `<i>` so it renders as the quiet green note; conversely, never let a Chinese `<i>` highlight be the last or only `<i>` on the back, or the template misreads it as the English original and drops its green underline styling. Since 2026-12-25 emphasis renders as coloured text with a matching underline and no background block: `<b>` muted blue #1663ad, revealed `<u>` warm terracotta-orange #b05a17, `<i>` green #2e7d46; the front cloze stays transparent text over an ink underline.

- Add plain tags that name the source and the concept, with no spaces inside a tag. Keep tags short enough to reuse on the next card from the same article.

## Deliver a CSV file, not a code block

- Write the cards to a UTF-8 CSV file with three columns in this order, front, back, and tags. Attach that file in the reply instead of pasting CSV text for the user to copy.

- Generate the file with a real CSV writer such as the Python `csv` module. Quoting by hand breaks as soon as a field contains a comma, a quote, or HTML.

- Keep each card on one row and use `<br>` for line breaks inside a field. Tell the user to enable Allow HTML on import.

- Name the file for its topic and date so a later batch does not overwrite it. Say how many cards the file holds and what each one covers, in one short message. Name the note type in that message. Concept cards import as Basic with front, back, and tags mapped in column order. Reserve the Cloze note type for a batch that tests exact sentences or terms, and say so when you use it.

## Check before sending

- Parse the finished file back with a CSV reader and confirm every row has exactly three fields and the row count matches the card count you will claim.

- Proofread the Chinese text in the file itself before delivery. Fix your own typos in the file and never ship a note asking the user to correct one while copying.

- Check that no traditional Chinese characters slipped into the simplified text and that every `<u>` and `<b>` tag is closed. Scan the file for the longest `<b>` and `<u>` segment in each field and shorten any that wraps a whole sentence. In a bilingual batch, confirm Chinese and English sit on separate `<br>` lines so the template script can downgrade the English.

- Read each front on its own and repair any card that leaks its answer or admits a second defensible answer. Drop a card that stays ambiguous after one repair.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a draft in chat first only when the user asks to approve wording before import.

- When the user only wants a suggestion about whether something is worth remembering, propose at most two cards and wait for a yes before writing the file.
