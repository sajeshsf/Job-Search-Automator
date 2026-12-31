# The People at companies tab

Two tabs of the Google Sheet `Networking` in the user's `Job Search Automator` folder, which also holds `Recruiters` and `Connections` (before v0.38: the file `Network Tracker`, with this tab named `Network`).

## Tab `People at companies`: one row per person

| Column | Header | Content |
|---|---|---|
| A | Send order | 1, 2, 3... in the order to contact people |
| B | Company | The company's short name, the same on all its rows |
| C | Name | As the source gives it |
| D | Title | As the source gives it, or `Title not found` |
| E | Connection note | Ready to paste |
| F | LinkedIn | Profile link if a search result or company page gave it for this person at this company. Otherwise a people search link: `https://www.linkedin.com/search/results/people/?keywords=<name> <company>`, URL-encoded |
| G | Link type | `Profile` or `Search` |
| H | Status | `To send` when added. The user changes it to `Sent`, `Connected`, `Replied` or `Skip` |
| I | Date sent | The user's |
| J | Follow up on | The user's |
| K | Check first | What to check before sending: an old source, an acquisition, a missing title, someone already contacted. Blank if nothing |
| L | Job applied for | The title, or the best-scoring one if there are several |
| M | Job Refs | Every Job Ref applied to at the company, separated by `, ` |
| N | Source for title | The page that names the person |
| O | Found on | `YYYY-MM-DD` |

## Tab `Summary`

| A | B |
|---|---|
| Companies | `=SUMPRODUCT((Network!B2:B<>"")/COUNTIF(Network!B2:B,Network!B2:B&""))` |
| People listed | `=COUNTA(Network!C2:C)` |
| To send | `=COUNTIF(Network!H2:H,"To send")` |
| Sent, no answer yet | `=COUNTIF(Network!H2:H,"Sent")` |
| Connected or replied | `=COUNTIF(Network!H2:H,"Connected")+COUNTIF(Network!H2:H,"Replied")` |
| Sent in the last 7 days | `=COUNTIFS(Network!I2:I,">="&TODAY()-6,Network!I2:I,"<="&TODAY())` |

## Creating it
Create an empty Google Sheet with that name in the folder, name its tabs, and write the headers and formulas. Then freeze row 1 and columns A to C, wrap the text in D, E, K and L, and add a dropdown on H with the five statuses. If a formatting step isn't available, such as in a Chrome shortcut, skip it: the headers and rows are what matter.
