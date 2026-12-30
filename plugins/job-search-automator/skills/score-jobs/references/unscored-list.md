# The unscored list
There is no tab for it (Sam, 2026-12-23): unscored jobs are the `All jobs` rows with Status `Pre-score`. Read **every** one with a blank Gaps (M), from any day, in the reading order of `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`.
- **With the Sheets connector:** read `All jobs` A to AO, the `search` rows of Settings, `Companies of Interest` and column A of `Postings` once, and filter and sort the result with a short script. Don't read it into the conversation.
- **Through the page:** run this in the tab that has the sheet open, with the sheet's id and the gid of `All jobs`:
  ```js
  const text = await (await fetch('/spreadsheets/d/<id>/export?format=csv&gid=<gid>')).text();
  const rows = []; let row = [], cell = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) { if (ch !== '"') cell += ch; else if (text[i + 1] === '"') { cell += '"'; i++; } else quoted = false; }
    else if (ch === '"') quoted = true;
    else if (ch === ',') { row.push(cell); cell = ''; }
    else if (ch === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else if (ch !== '\r') cell += ch;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const at = name => rows[0].indexOf(name), get = (r, name) => r[at(name)] || '';
  const searches = [/* the Value of each `search` row in Settings, in order */];
  const saved = new Set([/* Job IDs in column A of Postings */]), sponsors = new Set([/* companies of interest, group 1, as listed */]), canada = new Set([/* group 2 */]);
  const inCanada = /canada|, (on|qc|bc|ab|mb|sk|ns|nb|nl|pe)\b|ontario|quebec|british columbia|alberta/i;
  const recent = new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10);
  const rank = r => { const i = searches.indexOf(get(r, 'Source search')); return i < 0 ? 999 : i; };
  const group = r => (get(r, 'Found Date') >= recent ? 0 : 3) + (sponsors.has(get(r, 'Company')) ? 0 : canada.has(get(r, 'Company')) && inCanada.test(get(r, 'Location')) ? 1 : 2);
  window.unscored = rows.slice(1)
    .filter(r => get(r, 'Status') === 'Pre-score' && !get(r, 'Gaps'))
    .sort((a, b) => group(a) - group(b) || rank(a) - rank(b) || get(b, 'Estimate') - get(a, 'Estimate') || get(b, 'Posted Date').localeCompare(get(a, 'Posted Date')))
    .map(r => [saved.has(get(r, 'Job ID')) ? 'saved' : 'to find', ...['Job ID', 'Title', 'Company', 'Location'].map(n => get(r, n))].join('|'));
  window.unscored.length + ' unscored';
  ```
  Then read it about 10 lines at a time: `window.unscored.slice(0, 10).join('\n')`.
