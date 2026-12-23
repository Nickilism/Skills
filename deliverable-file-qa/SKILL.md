# Verify downloadable files and scripts before shipping

## Verify every delivered link yourself

- Before sending a file or bundle, open each link exactly as the recipient would. Download it, check the byte size, and open the file in the target app or format. A link that looks right in your workspace but 404s for the user is the most common failure.

- Check every file in a multi-file delivery, not a sample. One broken link among eight shipped unnoticed because the single-file-per-message chain made it invisible until the user clicked it.

- For archives, import or install the actual contents instead of only listing them. An apkg that imports on iOS can still fail on Windows, so test on the platform the user named.

## Package for the recipient's machine

- Set the UTF-8 flag on zip entry names whenever filenames are not pure ASCII. Windows built-in extraction shows mojibake without it, and the user will not see the files you think you sent.

- Keep filenames short and avoid characters that Windows or iOS mangle. Count the entries after zipping and compare the count against the source list before you claim completeness.

- When filenames carry Chinese or Japanese text and the recipient is on Windows, extract the zip with a Windows-compatible tool or at least run `unzip -l` and inspect the byte-level names. Fix encoding before shipping, never after the user's report.

- When the file may be printed, embed emoji and icons as images instead of relying on a color emoji font. A color emoji font draws on screen but many printers skip it, so the marks vanish from the printed page without even a placeholder box. Check a print preview before shipping, and say in the handover that the print check passed.

## Simulate script startup and package install

- Treat a syntax check and unit tests of new helpers as insufficient for a script the user will run. Stub the host APIs, execute the whole file from the top through its entry point, and feed it the data states it will meet, including missing fields, an old saved format, and corrupt saved data. Batch edits can insert code before the definitions it uses, and only a startup run catches that order fault.

- Inspect the top of the file and the full diff after any scripted batch edit. Confirm nothing was inserted ahead of the definitions it depends on and no block landed in the wrong function.

- Verify every package manifest field against a known working package or the official examples before shipping, and diff the package structure against that reference. A type or visibility field copied from a sample can install invisibly, and required directories may be missing even when the archive opens cleanly.

- Resolve an unknown manifest field before delivery instead of shipping it with a caveat for the user to test. When the field cannot be verified locally, say plainly that install visibility is untested and give the fallback file in the same delivery.

- Simulate first run and repeat run for a package that carries data. With no existing data it restores the bundled copy, and with existing data it never overwrites it. Check both outcomes on the files the simulation actually wrote.

## Scripts that fetch data on the user's device

- Name whose address the requests come from before enabling any bulk fetch. A script installed on the user's phone sends from the user's address or their proxy exit, so rate limits and blocks land on them, not on this machine. Say that plainly when proposing automatic backfill.

- Count the total work before turning backfill on. Dedupe the items, state how many requests full coverage needs and how many page visits that means at the chosen batch size, and exclude huge archives by default in favour of fetching on demand. Start conservative with a small batch, a slow interval, and only the items on screen, because a first version that is too eager can get the user blocked before anyone sees the benefit.

- Fetch lazily where the design allows it. Default to the source that needs no extra request, load the costly source only when the user opens its tab or item, and cache per item so switching back and forth sends nothing twice.

- Show cached data first and never let an error hide it. A blocked, failed, or rate limited response falls back to the cached value, a stale value shows while it refreshes in the background, and only an item with nothing cached shows the blocked or empty state.

- Stop the queue on the first block and remember the cooldown across restarts. Persist the blocked until time with the data, send no probing requests during cooldown, and offer a manual reset for when the user changes address. Repeated probing can extend the block.

- Persist fetched data where reinstalling the package cannot erase it. Host cache storage may be cleared when a package is reinstalled or overwritten, so write results immediately into the durable record file beside the user's own records, migrate any old cache into it, and simulate a reinstall that clears cache before delivery.

- Type guard every remote response before using it. Check status and shape before mapping, parsing, or reading fields, because a rate limit or error page often returns plain text or markup where JSON was expected. Stub the startup and fetch paths with success, rate limit text, forbidden, empty, and malformed responses, and degrade to empty or cached data instead of crashing.

- Enumerate every template and page that displays a fetched field before shipping it. Build list items with the field present at creation when the host list does not refresh mutated objects, propagate a detail page result back to the lists on return, and confirm the empty state message renders above the list layer so a zero result explains itself instead of showing a bare zero.

- Make the installed version checkable and check it before debugging behaviour. Put the same version in the package manifest and the script, tell the user which version to confirm on device, and when they report the version unchanged, check for a duplicate install or a missed overwrite before shipping another fix. Prefer an update path that preserves their records and cached data.

## Hand over with the checks you ran

- Report exact byte sizes per file in the handover message. A user who sees a mismatched size can spot a truncated download without another round of questions.

- Say what you verified and name the environment. A line like "imported book 1 in Anki 26.9.3, 129 cards and 128 audio files loaded" is a claim. A line like "each package checked" is not. Claim only what you actually ran.

- When several files form one delivery, prefer one verified bundle over a chain of separate links, and give a clear expiry when the host expires links.

- When the deliverable is built from text the user supplied, name everything you added in the handover. Headers, continuation lines, labels, and rewording are yours to list, so the user never has to ask whether a line came from their source.

## When the user's device fails, suspect the package first

- If the user reports an open failure, reproduce it in their environment before telling them to re-download. An error like "invalid Zip archive" can point at your packaging rather than their download, and a wrong "your file is corrupt" verdict costs a full debug round plus trust.

- Re-run your own verification from the delivered artifact, not from the source files. The source may be fine while the shipped bundle is not.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- For a single small file, an email or chat attachment is often simpler than a link.

- When the recipient will edit the file, share one folder instead of many links so everyone sees the latest copy.

- For a sensitive file, prefer access for named people with an expiry over a link that anyone could forward.
