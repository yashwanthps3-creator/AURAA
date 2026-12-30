# AURA — rules for every tool working on this repo

**Privacy is the product.** AURA has no AI, no cloud, no analytics, no third-party scripts or fonts. Your data lives only in the phone's storage and in backup files you save yourself. Any change that sends data off the phone is rejected. `npm run verify` fails if app code references an outside host.

## Ownership
| Area | Owner |
|---|---|
| `index.html`, `sw.js`, `manifest.webmanifest`, icons | Claude (current builder) |
| `tests/`, `scripts/` | Claude; others may add tests |
| `tasks/`, docs | Whoever is working; log every change |
| Everything | Repo owner: final call |

`index.html` is the one file everyone touches. Flag crossings in the commit message: `[crosses into index.html] ...`.

## Rules
1. Push with `./gpush "message"`, never raw `git push`, never `--force`.
2. `npm run verify` must pass before code lands (gpush runs it).
3. Never commit backups (`aura-backup-*.json`), `.env`, keys or credentials.
4. Log work in `tasks/todo.md`, corrections in `tasks/lessons.md`. Read all of `tasks/` before changing anything.
5. When you change `index.html` or `sw.js`, bump `CACHE` in `sw.js` so phones pick up the update.
