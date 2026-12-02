# Source

- Upstream: https://github.com/pbakaus/impeccable (folder `.claude/skills/impeccable`), commit 4832897, skill version 4.13.0, engine 0.1.34.
- Licence: Apache 2.0 (`LICENSE`); third-party notices in `NOTICE.md`. Copied unchanged.
- Installed 2026-12-02 at the owner's request (reel DbDHNLwooBp, "5 skills").
- The launcher `scripts/impeccable` downloads its engine binary from the GitHub releases of the
  project on first use and checks it against `scripts/engine-checksums.txt` before running it.
- The design-detector hooks are off: `impeccable hooks` would edit `.claude/settings.local.json`.
  Do not turn them on without the owner's consent.
- Our own design skills still apply: design-taste-frontend decides the look of the Football Intel
  site (style D125); use impeccable for audits, critiques and polish passes.
