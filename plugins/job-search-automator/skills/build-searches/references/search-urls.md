# Building LinkedIn search URLs

Build one URL per title and location pair:

```
https://www.linkedin.com/jobs/search/?keywords=<title>&location=<location>&f_TPR=r604800
```

- URL-encode the title and the location (spaces as `%20`, `&` as `%26`, `,` as `%2C`).
- `f_TPR=r604800` limits results to the past week. The daily scan skips jobs it has already seen, so a week-long window catches anything posted since the last run, even after a missed day.
- Work mode from the `work_mode` setting: remote `2`, hybrid `3`, on-site `1`, joined with `%2C` when more than one applies, for example `&f_WT=1%2C3` for on-site or hybrid. For remote, use the country the user can work from (for example `United States`) as the location. Leave `f_WT` out when every mode is accepted. The scan reads LinkedIn's public list, which ignored the remote filter in a test (2026-12-29), so for a remote search also put the word `remote` at the start of the keywords: that brought country-wide postings to the top.
- A metro area works by name, such as `&location=Denver%20Metropolitan%20Area`.
- If the user names a seniority, add `&f_E=` with LinkedIn's codes, comma-separated (URL-encoded as `%2C`): 1 Internship, 2 Entry level, 3 Associate, 4 Mid-Senior level, 5 Director, 6 Executive.
- If the user wants jobs that are quick to apply to, add `&f_AL=true` to one search: it shows only Easy Apply jobs, and the search marks them as such.
- Don't add other filters unless the user asks for them.

Example: "Engineering Manager", remote from the United States, Director level:
```
https://www.linkedin.com/jobs/search/?keywords=Engineering%20Manager&location=United%20States&f_WT=2&f_E=5&f_TPR=r604800
```

If the user would rather set filters on LinkedIn themselves, ask them to run the search there and paste the URL from the address bar. Use pasted URLs exactly as written.
