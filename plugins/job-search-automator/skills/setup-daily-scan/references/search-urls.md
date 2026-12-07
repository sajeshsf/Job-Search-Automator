# Building LinkedIn search URLs

Build one URL per title and location pair:

```
https://www.linkedin.com/jobs/search/?keywords=<title>&location=<location>&f_TPR=r604800
```

- URL-encode the title and the location (spaces as `%20`, `&` as `%26`, `,` as `%2C`).
- `f_TPR=r604800` limits results to the past week. The daily scan skips jobs it has already seen, so a week-long window catches anything posted since the last run, even after a missed day.
- For remote roles, use the location the user wants to work from (for example `United States`) and add `&f_WT=2`. For hybrid, add `&f_WT=3`. For on-site, add `&f_WT=1`.
- If the user names a seniority, add `&f_E=` with LinkedIn's codes, comma-separated (URL-encoded as `%2C`): 1 Internship, 2 Entry level, 3 Associate, 4 Mid-Senior level, 5 Director, 6 Executive.
- Don't add other filters unless the user asks for them.

Example: "Engineering Manager", remote from the United States, Director level:
```
https://www.linkedin.com/jobs/search/?keywords=Engineering%20Manager&location=United%20States&f_WT=2&f_E=5&f_TPR=r604800
```

If the user would rather set filters on LinkedIn themselves, ask them to run the search there and paste the URL from the address bar. Use pasted URLs exactly as written.
