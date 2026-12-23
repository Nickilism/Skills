# Save articles to the Notion collection

## Match the saved standard first

- Open a few articles already in the collection before saving a new one. Match what the user's own saves look like, including field use, body completeness, icon, and tag count, instead of inventing a lighter format.

- Treat a share sheet or clipper save as the quality bar. When the user's saves carry full body text with images and formatting, an API save with a summary and a link is a downgrade, and saying so plainly beats presenting it as done.

- Check for an existing entry by URL and title before creating a page. Update or report the duplicate instead of adding a second copy.

## Fill every field the collection uses

- Put the Chinese summary in the Fleeting Notes field, not in the page body. Write about 300 to 400 characters covering the core argument and the key examples or turns, and count the characters before saving because a summary that feels long in drafting often lands well under the asked length.

- Start every Fleeting Notes summary the agent writes with an authorship prefix (for example 「muse记录：」), so it is distinguishable from the user's own notes at a glance. Never add the prefix to a note the user wrote.

- Put the full article text in the page body. Keep headings, emphasis, links, lists, quotes, and images in their places, and keep the original URL on the page. A body that drops images or flattens formatting needs a stated reason and a named gap.

- Fill Name, Source, and Url from the page itself. Leave Source empty when the source cannot be confirmed rather than guessing, and read the byline inside clipped body text when the URL alone does not name the source.

- Set the page icon to the site favicon as an external URL. When a domain serves no reachable favicon, leave the icon empty and list the page among the skipped instead of substituting a generic mark.

- Tag by content with two tags drawn from the existing tag set. One tag locates an article too loosely, and a new tag needs a reason the existing set cannot cover. Show the chosen pair in the report so the user can correct the reading.

## Verify the save by reading it back

- Fetch the created page after writing and check each field, the summary length, body completeness against the source, image presence, and the icon. A successful create call does not prove the body survived conversion.

- Report what was saved with the page link, the two tags, and any gap such as a missing image, an unconfirmed source, or an unreachable favicon. Name the gap in the same message, not after the user finds it.

- Keep the summary and tags usable later. They are the index the user searches and associates from in conversation, so write the summary to stand alone without opening the article.

## Backfill in bulk with an approval gate

- Survey before writing. Count how many entries lack the field, group them by what can be confirmed, and show the proposal with examples before any bulk write.

- Write the confirmed group only after the user approves it, and leave the uncertain group untouched when the user says so. Uncertain means the body is missing, the source cannot be confirmed, or the tag reading is a guess.

- Never fabricate a summary for an entry whose body is missing or unreadable. List those entries by title as skipped, with the reason, so the count reconciles.

- Reconcile the counts at the end. Report written, skipped, and remaining numbers that add up to the surveyed total, and keep a list file of what changed for later checks.

- Expect search and aggregate counts to lag right after a bulk write. Verify by fetching individual pages when a count looks wrong before writing again.

## Available connectors

- Notion connector for searching, creating, and reading pages and databases in the user's Notion workspace.


## Alternatives for better results

- Ask the user to save through their share sheet or clipper when the API path cannot carry images or formatting for a particular site, and fill the summary, tags, and icon afterwards.
