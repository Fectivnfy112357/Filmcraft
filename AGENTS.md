# Filmcraft repository guide

Use `plugins/filmcraft/skills/filmcraft-video/SKILL.md` for video creation, `filmcraft-audio/SKILL.md` for audio-only work, and `filmcraft-review/SKILL.md` for independent review.

The exact bundled dependency roots are `external-skills/motionharness` and `external-skills/video-shotcraft`. Read their applicable instructions and referenced resources. When invoking the dependency discovery helper, pass the absolute `external-skills` directory with `--skill-root` so a different installed version does not silently win.

Read current MotionHarness runtime documentation through `mh skill`. The reference snapshot in this repository is historical documentation, not a substitute for the installed runtime's contract.

Keep new film projects, renders, user data and runtime caches outside this source repository unless the user explicitly requests otherwise. Public-source work must not import private sessions or credentials. Do not edit vendored snapshots as part of making a film.

After repository packaging changes, run `python3 scripts/verify_bundle.py`. It verifies resource integrity and package relationships; it does not establish creative quality, motion fluency or successful video rendering.
