# tools

Scripts for people who work on the plugin. Users don't need them. Back to the [main README](../README.md).

- `build_skills.py` packages each skill as a folder and a zip in `dist/` that work without the rest of the plugin, for AI tools that take one skill at a time. It also reports what stops a skill from standing alone: files borrowed from other skills, long descriptions, too many files or words, and a shared file that points to another shared file. In the packaged copy, the settings list holds only the settings that skill uses. `--strict` turns those reports into failures, and CI runs it that way. It also writes `dist/packs/`: one zip per pack, and one with every single skill's zip, which the release workflow attaches to the release.
- `packs.json` says which skill is in which pack.
- `test_build_skills.py` tests it, and `test_job_record.py` checks that the [job record](../plugins/job-search-automator/references/job-record.md) names the same columns and statuses as the sheet, and that the recipes, example settings, packs and READMEs match the skills that exist. Run both with `python3 -m unittest discover tools`.
- [`run-scripts/`](run-scripts/README.md) holds copies of the Python scripts behind the maintainer's scheduled runs.
