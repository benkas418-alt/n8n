Source: https://github.com/obra/superpowers (skills/subagent-driven-development), MIT, commit 522986da, copied 2026-12-17.
Change: "superpowers:<name>" references renamed to "<name>" (not installed as a plugin).
Not installed: using-superpowers (forces itself on every message, with a SessionStart hook), writing-skills (skill-creator covers it), diagnosing-superpowers.
Use only when the owner asks for agents: it delegates each task to a subagent, which costs several times more than inline work (see fable-advisor in .claude/CLAUDE.md). Default: executing-plans.
