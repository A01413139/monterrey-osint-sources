# CLAUDE.md

## Goal

A curated list of official, public information sources about Monterrey, Nuevo León. Anyone (journalists, researchers, OSINT map projects) can see which official sources exist, whether they still work, and what their terms allow.

`sources.csv` is the data, `index.html` shows it on a map (GitHub Pages), and `check_links.py` checks the links (also every Monday, by GitHub Action).

## Most important rule: legal and ethical

Always follow "Ethics and legal" in the README. If you are not sure, mark the source `needs_review` and ask the owner.

- Official or clearly public sources only (government, city, state, universities, open data portals).
- Link only. Never copy or rehost video or images.
- No private, exposed or unsecured cameras, and none inside homes or businesses.
- No personal data: faces, plates, names, phone numbers or addresses. This repository is public, so this also applies to this file and to commits.
- Respect each site's terms and `robots.txt`. One simple request per URL, with a delay and the project's User-Agent.
- Every source needs an owner, a verified date, and a terms link if the site publishes terms.
- Official public pages can be `approved` for the map because we only link to them.
- `reuse` is separate from `status`. It shows if the data can be copied: `libre_uso`, `restricted` (for example non-commercial only) or `unknown`.
- Code is MIT, data is CC BY 4.0.

## Focus

- Monterrey and Nuevo León first. Do not add more federal sources.
- Real points with real locations, not homepages stacked in the city center.

## How to work

- Reply in Spanish, short and to the point: what changed and what is next.
- Do one step, show it, then go to the next.
- Ask before adding new sources.
- Commit and push after each step, with a clear message.

## Next steps, in order

1. [x] `git pull`.
2. [ ] Metrorrey: use `https://www.nl.gob.mx/metrorrey`. The site blocks robots, so the owner checks it in a browser. Mark it "verified manually" **only after the owner confirms**. Its marker shares INEGI's coordinates, so move it when approving it.
3. [x] Add the `reuse` column.
4. [x] Add the SIMA air quality stations with real coordinates, only from `aire.nl.gob.mx` (15 stations, read from the official station map on 2026-12-09).
5. [ ] Suggest more Monterrey sources with real locations (Metro stations, Protección Civil NL, official open data with coordinates). Ask before adding them.
