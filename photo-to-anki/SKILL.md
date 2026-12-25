---
name: photo-to-anki
description: 把书页照片或文字做成 Anki 卡片（用户自己的 iOS 笔记类型，pipe 分隔 CSV，Question|Answer|Writer|Book|NotionURL|OriginalQuote|Tags），问答卡与下划线挖空卡混用；公式用 MathJax 行内 \(...\) 渲染。用户发书页照片/文字并要求制卡时使用。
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
- Tags: the user's style `Book::Chapter` (e.g. `A_Brief_History_of_Intelligence::12_Mice_in_the_Imaginarium`); use chapter when known, else concept.
- Validate by script: 7 fields per row, no `|`, raw newlines, or double quotes inside fields; escape stray `<`/`>`/`&`. MathJax: every `\(` has a matching `\)`; no literal `|` inside formulas (use `\vert` / `\mid`); no raw `<` `>` inside `\(...\)` (use `\lt` `\gt` `\le` `\ge`). Every Answer ends with a page tag (see 3d).

## 2. Language rule
- Source in English → English first, `<br>`, then Chinese translation (Question and Answer).
- Source in Chinese → Chinese only. No bilingual cards.

## 3. Two card styles — mix them, pick per fact
- **Q&A**: Question / Answer as above.
- **Fill-in-the-blank (挖空)**: The user's Anki turns **underlined text into a cloze automatically**. So write a statement in the Question field and wrap the hidden keyword(s) in `<u>…</u>`. Answer may hold a short context anchor (or stay empty). Prefer this for terms, names, numbers, key relationships. Max 2–3 underlines per card, ideally 1.

## 3b. Styling — the user's card template CSS (card-style redesign 2026-12-24)
- These cards land in the book-excerpt deck: light warm-grey page, white rounded cards, Tags as a blue capsule above the question card, Book/Writer as secondary meta under the answer, OriginalQuote behind a "显示原文摘录" collapsible. Question renders 20px serif, Answer 17px.
- `<u>` = the blank: on the front (`.zm u`) text is transparent over a blank underline; on the back (`.bm u`) it shows as warm terracotta-orange text (#b05a17) with a matching underline (since 2026-12-25; no background blocks). Use `<u>` ONLY for words the user must recall.
- `<b>`/`<strong>` = muted blue text (#1663ad) with a matching underline. Use sparingly for key terms on the back/context, never on the front of a fill-in card next to the blank (would draw the eye / leak).
- `<i>`/`<em>` = green text (#2e7d46) with a matching underline, NOT italic. Use for a secondary highlight (e.g. a contrasting term in comparison cards). Never use `<i>` for book titles, English phrases, or ordinary italics.
- Long highlighted segments now wrap (the old `nowrap` overflow is gone), but still highlight short phrases only — a whole-sentence highlight buries the point.
- `<span class="hint">…</span>` = faint grey text → use for disambiguating hints.
- `<span class="biaoqian">…</span>` = blue capsule label → use for source/page/date lines and "常识补充（非原文）" notes.
- Avoid inline colour/size styles; rely on these classes. Left-aligned; keep lines short. The template script downgrades a pure-English line (no Chinese characters, at least three English words) inside Question/Answer to smaller grey text, order notwithstanding — English-first bilingual lines are downgraded too. Keep Chinese and English on separate `<br>` lines so the script can tell them apart; a short English fragment under three words stays at main size. Book/Writer, the quote toggle, and OriginalQuote are not downgraded.

## 3c. Formulas — MathJax inline (added 2026-12-03)
- Anki (including AnkiMobile) renders MathJax natively, no extra setup. Use **inline mode `\(...\)`** for every formula, even one that stands alone on the book page — it keeps the short-line card layout. Use display mode `\[...\]` only when a formula is genuinely too long to read inline (multi-line derivation).
- Write formulas in LaTeX inside `\(...\)`: `\(E = mc^2\)`, `\(\frac{a}{b}\)`, `\(x_{n+1}\)`, `\(\sqrt{x}\)`, `\(\sum_{i=1}^{n}\)`. Convert Unicode superscripts/subscripts from the page (² ³ ½) into LaTeX (`^2` `^3` `\frac{1}{2}`) — never leave them as plain text inside `\(...\)`.
- Transcribe the source formula into `\(...\)` LaTeX in Question/Answer and in OriginalQuote (e.g. book shows "E = mc²" → `\(E = mc^2\)`).
- **Never put `<u>` inside or touching `\(...\)`** — the cloze underline breaks MathJax rendering. If the formula itself is what must be recalled, use a Q&A card (Question states the relation in words, Answer gives the formula). If testing a symbol's meaning, blank the word *outside* the math.
- CSV safety inside formulas: a literal `|` (absolute value, set-builder "such that") would break the pipe-separated CSV — write `\vert` / `\lvert … \rvert` / `\mid` instead. Never use raw `<` or `>` inside `\(...\)` — write `\lt` `\gt` `\le` `\ge` `\ne`.
- Keep formulas short; split a long derivation across cards (one card = one atomic fact, principle 1).
- Examples:
  - Q&A (formula as the answer): Question: "What is Einstein's mass-energy equation?<br>爱因斯坦的质能方程是什么？" Answer: "`\(E = mc^2\)`<br>`\(E\)` 是能量，`\(m\)` 是质量，`\(c\)` 是光速。"
  - Fill-in (formula in the stem, blank outside the math): Question: "The speed of light is written as <u>c</u> in `\(E = mc^2\)`.<br>光速在质能方程 `\(E = mc^2\)` 中写作 <u>c</u>。" Answer: "c — the speed of light 光速。"

## 3d. Page tags — every card cites its page
- End **every** Answer with a page tag on its own line: `<br><span class='biaoqian'>《书名》p.页码</span>`.
  - Single page: `《心灵与物质》p.164`. Spanning two pages: `《心灵与物质》p.164–165` (en dash `–`, not hyphen).
  - The title in the tag is the book the photographed pages actually come from — it can differ from the Book column when one volume holds several works (e.g. Book column `生命是什么`, tag `《心灵与物质》`).
  - Use the exact page(s) the card's fact comes from, not the whole photo batch's range.
- Purpose: during review the user can locate the source passage immediately. It also exposes thin cards: an Answer that is *only* the tag is a bare cloze — prefer adding a short context anchor (see 3).
- CSS prerequisite: the book-excerpt deck template defines `.biaoqian` as a blue capsule label (since the 2026-12-24 redesign), so the page tag renders as a small pill at the end of the Answer.
- Validation: script-check that every Answer ends with a `biaoqian` page tag (see 1).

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
