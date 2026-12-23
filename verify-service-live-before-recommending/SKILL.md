# Verify a service is still live before recommending it

## Check the provider first

- Check the provider own current help docs and status page before you recommend a service that needs setup, such as hosting, pages, an API or a sync tool.

- Treat a third-party action README, a tutorial or an old guide as a claim about the service, not as proof that the service still runs.

- Search the provider own docs for discontinuation, shutdown, sunset and deprecated, and check the date on every result you rely on.

- Read the provider docs with `browser.open` first, and start a live browser task with `browser.browse` only when that read fails, is blocked or does not settle whether the service still runs.

- Treat silence in the provider own docs as unconfirmed, and say so in plain words instead of presenting the service as a safe first choice.

## Gate setup work on the check

- Ask the user to create an account, a repo, a key, a token or a secret only after the provider check passes.

- Ask the user to start real-name auth, billing setup or a DNS change only after the provider check passes.

- Offer a confirmed live alternative first when the first choice is unconfirmed or discontinued, and name the check that confirmed the alternative.

- Stop the setup and say plainly that the service is gone when the provider docs show it was discontinued, even when a third-party tool for it still exists.

- Revert any setup step you already asked for when the check fails, and correct the record that named the service, so the next session does not repeat the recommendation.

## Present what you verified

- Name the provider page you checked and the date on it when you recommend a service.

- Name the exact feature you verified, such as static pages hosting with automated deploys, instead of naming the service in general.

- Say what you could not verify when the provider page is stale or silent, and say what would settle it.

- Say nothing about a service liveness that you have not checked in this session when the user is about to spend setup work on it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the provider they already use when the task allows a known live service instead of a new one.

- Pick a service with a current status page and a dated changelog when two options otherwise tie, since the next check will be faster.
