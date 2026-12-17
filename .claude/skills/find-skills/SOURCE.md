Source: https://github.com/vercel-labs/skills (skills/find-skills), MIT, commit 97dc0683, updated 2026-12-17.
In a cloud session the search needs skills.sh and www.skills.sh in the environment allowlist (added 2026-12-17)
and Node must use the proxy: NODE_USE_ENV_PROXY=1 npx -y skills find <words>. Without that it prints "No skills found".
Before `npx skills add`, read the skill (licence, hooks, scripts, keys) as for any vendored skill; prefer copying
into .claude/skills with a SOURCE.md so the next cloud session has it.
