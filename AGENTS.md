# scoop-tasklumen

Instructions for coding agents. `CLAUDE.md` only imports this file.
<!-- BEGIN core-rules v2 (generated from the shared core-rules.md; do not edit by hand) -->

## Core rules (apply to every agent)

- Read this file first. If `HANDOFF.local.md` or `NOTES.local.md` exist next to it, read them too (local only, not in git).
- Never push, force-push or create remotes unless the owner explicitly asks. Work on a branch named `agent/<tool>-<topic>`; merge to `main` only through a pull request.
- Never commit or print secrets (`.env`, keys, tokens). Keep personal paths, emails and private repo names out of tracked files.
- Package managers: JavaScript uses the one the repo's lockfile shows (`npm` for `package-lock.json`, otherwise `pnpm`), Python uses `uv`. Do not switch without being asked.
- Dev servers listen on `127.0.0.1` only, unless the owner asks otherwise.
- Do not delete or overwrite user data. Move it to an archive folder or ask first, and do a dry run before bulk changes.
- Make the smallest change that solves the task. Run this project's own check and test commands (see Run and Test in this file) and say what you ran and what you could not verify.
- If you have no access to the repository (a chat-only agent), return a unified diff or complete files, and list what the owner should verify.

<!-- END core-rules -->

## Purpose

A [Scoop](https://scoop.sh) bucket with one manifest, `bucket/tasklumen.json`, for [Tasklumen](https://github.com/solvaris-studio/tasklumen). No application code and no build.

| File | What it does |
|---|---|
| `bucket/tasklumen.json` | the manifest, for x64 and ARM64 |
| `scripts/update_manifest.py` | puts a new version into it, standard library only |
| `.github/workflows/update-manifest.yml` | runs the script every six hours and opens a pull request |
| `.github/workflows/test.yml` | installs and uninstalls with Scoop on machines of GitHub |

## Rules

- `pre_install` deletes `tasklumen.portable`. With that file the app keeps settings and history beside the program, and every update of Scoop would leave them behind. Do not replace this with `persist`: the app writes its files anew each time, which breaks the links that `persist` makes.
- `post_uninstall` runs during an update too. Keep its question about `$cmd`.
- The app sees from Scoop's own files beside it that it came from Scoop, and then does not update itself.
- Never guess a hash. The script takes it from `SHA256SUMS.txt` and compares it with the download.
- One pull request per version, with the version in its title. Nobody pushes to `main`.
- The script takes only stable versions, since there is one. `checkver` in the manifest does the same, and only Scoop's own maintainer tools read it.
- No keys, tokens or other secrets are needed here. Do not add any.

## Check a change

- `python scripts/update_manifest.py <new folder>` does what the workflow does. It downloads about 35 MB if there is a newer version.
- The manifest against Scoop's schema, in PowerShell 7: `Test-Json -Path bucket/tasklumen.json -SchemaFile <schema.json of Scoop>`.
- On a PC with Scoop: `scoop install .\bucket\tasklumen.json`, then `scoop uninstall tasklumen`.
