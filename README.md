# lobby-show

CHeKT Support slideshow for the lobby TV: https://rarendell.github.io/lobby-show/

This repository is public. Never put customer names, ticket subjects or ticket numbers here (dealer quotes in `praise.json` are approved first).

| File | What it is |
|---|---|
| `index.html` | The slides. An open page reloads itself within about 20 minutes of a change. |
| `data.json` | Daily support totals for the past year. Refreshed hourly, weekdays 5am-7pm Central, from Zoho Desk by a Claude scheduled task named "Lobby show hourly numbers". |
| `praise.json` | Chat ratings and dealer quotes. Changed only after Randy approves. |
| `refresh.py` | Turns a list of Zoho Desk tickets into new totals in `data.json`. |
| `logo.png` | CHeKT logo |

An open page checks for new numbers every 5 minutes. If the numbers stop updating, look at the "Updated" time on the Support slide and at the scheduled task's recent runs.
