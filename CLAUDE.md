# Riyaziyyat Dostu – Claude Code 작업 안내

Azerbaijani-language math worksheet site for children in Georgia (grades 1–6, books `1-1` … `6-2`).
The owner speaks Korean and is not a developer: explain in plain Korean, avoid jargon, and always say
what is live and what is not.

**Before any change, load the project skill `riyaziyyat-site`** (`.claude/skills/riyaziyyat-site/SKILL.md`).
It holds the repo map, house rules (formal Azerbaijani, text ↔ audio ids, TTS settings, design, privacy)
and the full workflow. This file only adds what the skill does not cover.

## Where things live

| What | Where | How it goes live |
|---|---|---|
| Website | GitHub `skyazery/riyaziyyat`, branch `main` → GitHub Pages | `git push` to `main` (only when the owner says so) |
| Local copy | `~/riyaziyyat` (same repo, `origin` = GitHub) | — |
| Sheet program | `apps-script/Code.gs` | Owner pastes it into Extensions → Apps Script, then **Deploy → Manage deployments → ✏️ → New version** (never "New deployment": that changes the URL in `sagird.js`) |
| Student data | Owner's Google Sheet (tabs: Şagirdlər, Qeydiyyat, Gündəlik, Hesabatlar, Ayarlar, per-book result/level tabs) | Read/write through the Google Sheets connector |
| Web app URL | `API_URL` in `sagird.js` | Must not change |

Sheet URL: kept only on the owner's Mac in `CLAUDE.local.md` (gitignored). This repo is public, so
never commit the sheet link or id.

## Working rules

- Start every session with `git fetch` and make sure `main` is up to date with `origin/main`
  (the owner may also edit on GitHub directly). Work on a branch, never straight on `main`.
- Preview: `.claude/launch.json` has `riyaziyyat` (python http.server on 127.0.0.1:8765). Check at phone size (375×812).
- Run `python3 .claude/skills/riyaziyyat-site/scripts/check_site.py` before committing.
- Commit messages in Azerbaijani (repo style). Push the branch; merge to `main` only after the owner approves.
  After going live, fetch the changed file from the live site with a cache-busting query to confirm.
- Google Sheet: reading is fine. Ask before writing, and always ask before deleting or overwriting
  student rows. Never copy phone numbers, birth dates or other personal data into the repo, commits or chat.
- Tools on this Mac: `git`, `python3`. No Node/`npm`/`clasp`/`gh` (ask before installing anything).
- `video/` is a separate local video project (see `video/`), not part of the site; it is untracked on purpose.
