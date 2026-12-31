# scripts/

Up: [plugin README](../README.md)

Reusable helper scripts shipped with the Antigravity plugin (no external pip or npm packages required). Every script is generic and contains no personal data.

| File | What it does |
|---|---|
| [safety-guard.mjs](safety-guard.mjs) | `PreToolUse` hook (`hooks.json`) blocking outbound Gmail sends/deletes/archives, destructive Drive/Sheets/Docs deletes, and writing private CV/sheet data into git repos. |
| [sheet_ops.py](sheet_ops.py) | Header-aware Google Sheets helper (`unscored`, `build-updates`, `mark-referrals`, `append-tsv`, `audit`) supporting the v0.38 four-sheet layout and legacy sheets without overwriting formulas. |
| [prepare_batches.py](prepare_batches.py) | Dealbreaker flag scanner (`dealbreakers.md`, distinguishing security clearances from FDA/safety clearances) and 25-job batch splitter for parallel `job-scorer` subagents. |
| [build_doc.py](build_doc.py) | Pure-stdlib OOXML (`.docx`) generator for MIT CAPD resumes and 1-page cover letters, with optional headless LibreOffice PDF conversion. |
| [verify-resume-pdf.mjs](verify-resume-pdf.mjs) | Uploads HTML/DOCX to Google Docs, exports PDF, and verifies Times New Roman (`pdffonts`), page count, and word counts (`pdftotext`) for resumes and cover letters. |
| [fetch-boards.mjs](fetch-boards.mjs) | Headless Node.js `vm` wrapper reusing `references/collector.js` for public Greenhouse, Lever, and Ashby job boards. |
| [lookup-filings.mjs](lookup-filings.mjs) | Headless Node.js wrapper reusing `skills/sponsor-lookup/references/filings.js` for DOL PERM and Canada LMIA datasets. |
| [test_scripts.py](test_scripts.py) | Unit tests for all Python and Node.js helper scripts (`python3 -m unittest plugins/job-search-automator/scripts/test_scripts.py`). |
