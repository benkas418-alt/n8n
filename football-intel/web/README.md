# Private site (Supabase + Vercel)

Decision D57, plan `docs/DEPLOYMENT_PLAN.md` section 10.

```mermaid
flowchart LR
  GA[GitHub Actions<br/>daily cycle] -->|export-supabase<br/>secret key| SB[(Supabase<br/>snapshots, profiles)]
  V[Vercel<br/>static site] -->|publishable key + session| SB
  U[Invited user] --> V
```

- `site.js`: sign-in, account request with an invitation code, accounts page for the
  super admin, data read from the `snapshots` table.
- `build.sh`: copies the dashboard from `src/footintel/api/static` into `dist/` and adds
  the Supabase layer, `_headers` and `_redirects`. Cloudflare Pages runs it at each deployment.
- Site: https://benkassiyfootball.pages.dev (Cloudflare Pages project `benkassiyfootball`:
  root directory `football-intel/web`, command `bash build.sh`, output `dist`, variable
  `SKIP_DEPENDENCY_INSTALL=1`). The old Vercel address stays until D143 ends.
- `../supabase/migrations/`: tables, row level security, account functions.
- `.github/workflows/util-football-intel-daily.yml`: daily cycle, encrypted state in the
  Actions cache, export to Supabase.

## Deploy a new version of the site

Since 2026-11-29 (D125) Vercel builds the site from GitHub. jsDelivr no longer serves this
repository: it is larger than the 50 MB jsDelivr limit.

Project settings: root directory `football-intel/web`, install command `true`, build command
`bash build.sh`, output directory `dist`. The headers (CSP) come from `web/vercel.json`.
Every script and style is served by Vercel itself (`'self'` in the CSP).

1. Merge the change into `master`.
2. Create a production deployment of the `benkas418-alt/n8n` repository, ref `master`. Use the
   Vercel MCP tool `create_deployment` with a `gitSource`, or the Vercel dashboard.
3. If you change an inline `<script>` in `index.html` or `value.html`, update its `sha256-…`
   hash in `web/vercel.json`. Otherwise the browser blocks the script.

`CDN_COMMIT` in `build.sh` still works for a repository under 50 MB. Do not use it here.

Data changes need no deployment: the daily export writes them to Supabase.

## Installable app and offline copy (D127)

- `manifest.webmanifest` and `icons/` make the site installable. On Android, open the site in
  Chrome, then menu, then "Add to home screen" (or "Install app").
- `sw.js` is the service worker. It asks the network first and keeps each answer. Without a
  network, or after 5 seconds on a slow one, it returns the last copy and the page shows a pill.
- Change `SHELL` or `DATA` in `sw.js` (`fi-shell-v2`, `fi-data-v2`) when the stored format
  changes. `site.js` uses the same `DATA` name: change both.
- The CSP needs `'self'` in `connect-src`: the service worker fetches the site files.

## Accounts

| Status | Meaning |
|---|---|
| `en_attente` | Request sent with a valid code; cannot see data |
| `actif` | Approved by the super admin |
| `refuse` / `suspendu` | No access |

The super admin is the account whose e-mail is in `private.settings`
(`superadmin_email`). It is not in this public repository. To change it, run in the
Supabase SQL editor:

```sql
update private.settings set value = 'new@address' where key = 'superadmin_email';
```

Open signup stays off (`open_signup = 'false'`). Only invitation codes work.

## One-time setup (owner)

1. Supabase, Authentication > URL Configuration: set Site URL to
   `https://benkassiyfootball.pages.dev` and add `https://benkassiyfootball.pages.dev/**`
   to Redirect URLs. Without it, confirmation and password links point to localhost.
2. Supabase, Project Settings > API Keys: create a secret key.
3. GitHub, repository Settings > Secrets and variables > Actions:
   - variable `SUPABASE_URL` = `https://mnwyipiakbleihdfpegg.supabase.co`
   - secret `SUPABASE_SECRET_KEY` = the secret key of step 2
   - secret `FOOTINTEL_STATE_KEY` = a long random password (encrypts the cached database;
     keep a copy: without it the state cannot be read)
   - optional secrets: `FOOTBALL_DATA_ORG_KEY`, `ODDS_API_KEY`, `TELEGRAM_BOT_TOKEN`,
     `TELEGRAM_CHAT_ID`
   - weekly report by e-mail (optional): variables `SMTP_HOST` (`smtp.gmail.com`),
     `SMTP_USER` (the sending Gmail address), `REPORT_TO` (recipients, comma-separated);
     secret `SMTP_PASSWORD` = a Gmail app password (Google account > Security >
     2-step verification > App passwords), never the account password. To check the
     settings without a full cycle, run Actions > football-intel: e-mail test
4. Merge the branch into `master`: scheduled workflows run only from the default branch.
   Then start the workflow once by hand (Actions > football-intel > Run workflow).
5. Sign up on the site with the super admin e-mail (no code needed), confirm the e-mail.

## Limits

- Supabase free: 500 MB database, project paused after 7 days without activity (the
  daily export prevents it), a few auth e-mails per hour with the built-in sender.
- Only the default period of each competition is exported; other periods show the
  default one. Personal picks and the local administration page are not on the site.
