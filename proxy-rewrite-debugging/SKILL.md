# Debug iOS proxy response rewrites

## Find the trigger in a fresh capture

- Read the capture the user supplies and find the endpoint whose response carries the state that drives the prompt or page you want to block.

- Ask for a cold start capture when the first capture is unclear and tell the user to kill the app fully, start the capture, then open the app.

- Check whether the trigger endpoint was called at all in the capture before you blame the rewrite.

- Treat a missing trigger call as cached state and tell the user the app reused a stored answer, so no rewrite could run.

- Mark any field whose meaning you cannot confirm from the capture as unverified and do not build the fix on it alone.

## Rewrite the response and block the follow-on

- Rewrite the response with a precise JSON edit when the proxy supports scripting and use plain text replacement only when scripting is unavailable.

- Check the proxy version the user runs before you rely on a newer rewrite feature and name the version the feature needs.

- Use a complete and valid placeholder value for a faked field and keep masked or starred values out of fields the app may validate.

- Add a reject or block for the follow-on endpoints as a second layer, so the prompt cannot open even when the rewrite fails.

- Label every speculative field change as speculative and keep it separate from the change the capture proves.

## Handle certificate pinning and proxy skips

- Read the proxy inspector state first when rules stop working and look for a skipped or rejected domain.

- Treat a pinned connection as a per connection failure in one proxy and a whole domain skip in another only when you have seen that behaviour on the device in front of you.

- Remember that a proxy sees only the server name and address before decryption, so it cannot pick out one pinned connection by path.

- Use the proxy manual reset for a skipped domain as a temporary restore and tell the user the next launch can skip it again.

- Check the proxy official documentation for the skip behaviour before you claim a switch exists and report what the documentation does and does not offer.

## Verify before you declare it fixed

- Require a cold start test with the rewrite active and a fresh capture that shows the rewritten field before you call the fix working.

- Read a blank prompt as proof the block ran and the trigger did not, not as proof the rewrite worked.

- Ask for the fresh capture when the popup still appears after a rewrite and check the field value in that capture before you change the theory.

- Verify a handover from another agent against the official documentation yourself and report what you confirmed and what you added beyond it.

- Keep a draft fix parked until the user reports the cold start result and name the exact cue that will activate it.

- Tell the user what you verified, what is still untested, and what could still defeat the fix on the server side.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to test the working proxy first when two proxies behave differently, and keep the blocked proxy as a documented limit rather than a second fix attempt.

- Offer a server side check as the next step when a prompt survives every client rewrite, since client blocking cannot beat a server enforced requirement.
