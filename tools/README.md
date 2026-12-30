# tools

Scripts for people who work on the plugin. Users don't need them. Back to the [main README](../README.md).

- `build_skills.py` packages each skill as a folder and a zip in `dist/` that work without the rest of the plugin, for AI tools that take one skill at a time. It also reports what stops a skill from standing alone: files borrowed from other skills, long descriptions, too many files.
- `test_build_skills.py` tests it, and `test_job_record.py` checks that the [job record](../plugins/job-search-automator/references/job-record.md) names the same columns and statuses as the sheet. Run both with `python3 -m unittest discover tools`.
