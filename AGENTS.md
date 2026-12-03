# Filmcraft repository guide

In `plugins/filmcraft/skills/`, use `filmcraft-video/SKILL.md` for video creation, `filmcraft-product-film/SKILL.md` for product films, `filmcraft-audio/SKILL.md` for audio-only work, and `filmcraft-review/SKILL.md` for independent review.

Read the bundled dependencies under `plugins/filmcraft/skills/motionharness` and `plugins/filmcraft/skills/video-shotcraft`. The dependency discovery helper resolves those paths from the current package. The separate `external-skills/` tree preserves the historical dependency snapshot.

Read current MotionHarness runtime documentation through `mh skill`. The reference snapshot in this repository is historical documentation, not a substitute for the installed runtime's contract.

Keep new film projects, renders, user data and runtime caches outside this source repository unless the user explicitly requests otherwise. Public-source work must not import private sessions or credentials. Do not edit vendored snapshots as part of making a film.

After repository packaging changes, run `python3 scripts/verify_bundle.py`. It verifies resource integrity and package relationships; it does not establish creative quality, motion fluency or successful video rendering.
