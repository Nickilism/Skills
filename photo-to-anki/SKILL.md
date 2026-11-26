---
name: photo-to-anki
description: 把书页照片或文字做成 Anki 卡片（用户自己的 iOS 笔记类型，pipe 分隔 CSV，Question|Answer|Writer|Book|NotionURL|OriginalQuote|Tags），问答卡与下划线挖空卡混用。用户发书页照片/文字并要求制卡时使用。
---

# photo-to-anki

Use whenever the user sends book-page photos / text and wants Anki cards. 

## 1. Output format (the user's own iOS Anki note type — required)
- The user uses **Anki on iOS**; deliver a UTF-8 **.csv, fields separated by `|`** (not TXT/TSV).
- Fields in order: `Question | Answer | Writer | Book | NotionURL | OriginalQuote | Tags`
- Header lines:
```
#separator:Pipe
#html:true
#columns:Question|Answer|Writer|Book|NotionURL|OriginalQuote|Tags
#tags column:7
```
- Don't set `#notetype` (the user maps it on import).
- Writer = author(s); Book = book title; NotionURL = empty.
- OriginalQuote = verbatim transcription of the source passage, starting with `◆ `, speech bubbles in parentheses, `<br>` for line breaks.
- Tags: style `Book::Chapter` (e.g. `A_Brief_History_of_Intelligence::12_Mice_in_the_Imaginarium`); use chapter when known, else concept.
- Validate by script: 7 fields per row, no `|`, raw newlines, or double quotes inside fields; escape stray `<`/`>`/`&`.

## 2. Language rule
- Source in English → English first, `<br>`, then Chinese translation (Question and Answer).
- Source in Chinese → Chinese only. No bilingual cards.

## 3. Two card styles — mix them, pick per fact
- **Q&A**: Question / Answer as above.
- **Fill-in-the-blank (挖空)**: The user's Anki turns **underlined text into a cloze automatically**. So write a statement in the Question field and wrap the hidden keyword(s) in `<u>…</u>`. Answer may hold a short context anchor (or stay empty). Prefer this for terms, names, numbers, key relationships. Max 2–3 underlines per card, ideally 1.

## 3b. Styling — the user's card template CSS
- `<u>` = the blank: on the front (`.zm u`) text is transparent with an underline; on the back (`.bm u`) it shows as white text on a blue pill. Use `<u>` ONLY for words the user must recall.
- `<b>`/`<strong>` = white text on a blue pill (#3580ea). Use sparingly for key terms on the back/context, never on the front of a fill-in card next to the blank (would draw the eye / leak).
- `<i>`/`<em>` = white text on a **green** pill, NOT italic. Use for a secondary highlight (e.g. a contrasting term in comparison cards). Never use `<i>` for book titles, English phrases, or ordinary italics.
- `<span class="hint">…</span>` = light-grey text → use for disambiguating hints.
- `<span class="biaoqian">…</span>` = small grey label → use for source/page/date lines and "常识补充（非原文）" notes.
- Avoid inline colour/size styles; rely on these classes. Left-aligned, Verdana 16px, so keep lines short.

## 4. Card-design principles (Deckhand / Wozniak / Matuschak / Nielsen)
1. **Minimum information**: one card = one atomic fact. Split compound statements. Only card a fact worth ~10 min of future time.
2. **Test production, not recognition**: hide the term itself when the term matters; no yes/no cards (rephrase to force recall).
3. **Rephrase in fresh words**: don't blank a sentence copied verbatim from the page (memorized by shape). The verbatim text lives in OriginalQuote.
4. **Short stems** (~15–25 words / ~40 Chinese chars) with enough context to be answerable without leaking the answer; check the surrounding text doesn't reword the hidden part.
5. **Unique answerability**: if a second defensible answer exists, add a disambiguating clause or a hint in parentheses.
6. **Context anchor**: on the back (Answer), add the book's example/illustration that situates the fact — never a restatement of the answer.
7. **Confusable concepts** (e.g. 纳什均衡 vs 帕累托效率): add explicit comparison cards stating the key distinction.
8. **Sets/sequences**: one card per item or overlapping cards, never one mega-list card.
9. **"It depends" answers**: put the condition into the question.
10. **Grounding**: card only what the page says. Anything added from general knowledge (e.g. answering a question the page only poses) must be marked on the card as 常识补充（非原文）. Fact-check doubtful claims with a quick search and flag, don't silently rewrite.
11. **Overgenerate, then filter**: draft more than needed; before delivering, re-read each card "blind" (stem only) and drop/repair ambiguous or answer-leaking ones. Repair once; if still weak, drop.

## 5. Delivery
Send the CSV file to the user; reply in one short Chinese bubble with card count and concepts covered. Flag any inferred field (e.g. author) for the user to confirm.
