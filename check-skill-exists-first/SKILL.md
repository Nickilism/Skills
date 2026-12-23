# Check whether a skill already exists

## Search every source before you declare absence

- Run `muse.skill_search` with the task keywords before you answer whether a ready-made skill exists, and read the closest match instead of trusting its description alone.

- List the installed custom skills directory and check the folder names against the task, since a skill can be installed without ranking in search.

- Run `muse.connector_search` when the task touches a service, since a connector doc can cover the need even when no skill does.

- Check the user's own Skills repo (if they have one) through the GitHub connector, list its tree, and read the SKILL.md of any folder whose name matches the task.

- Check any other skill repo the user named in this conversation or an earlier one, such as a repo they linked when asking about a similar task, before you conclude nothing exists.

- Say no ready-made skill exists only after every source above returned nothing, and name the sources you checked in the same answer.

## Treat a skill the user supplies as the first thing to check

- Open the link or name the user gives before you build an ad hoc version or answer from memory, and read its SKILL.md to judge whether it fits the task.

- Use the supplied skill when it fits, even when you already gave an ad hoc answer, and say plainly that the skill version supersedes the earlier one.

- Install it from its real source and verify it from the installed location, and report any fix you made while installing, such as a typo you corrected or a tool mapping you added.

## Present what you found

- Name the skill you found and where it lives, or name every source you checked when you found nothing.

- Name only the sources you actually checked.

- Say what a close skill covers and what it leaves out, instead of calling it a miss.

## Available connectors

- GitHub connector for listing the user's Skills repo and reading a candidate skill from it.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the repo link or the skill name when the task hints at a skill they may already own, instead of guessing from memory.

- Offer to install a found skill and test it on the user's real task before you treat it as the answer.
