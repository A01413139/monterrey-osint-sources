# CLAUDE.md

## Goal

A curated list of official, public information sources about Monterrey, Nuevo León. `sources.csv` is the data, `index.html` shows it on a map (GitHub Pages), and `check_links.py` checks the links (also every Monday, by GitHub Action).

## Legal rules

Summary only. The full rules are in the README, under "Ethics and legal".

- Official or clearly public sources only (government, city, state, universities, open data portals).
- Link only. Never copy or rehost video or images.
- No private, exposed or unsecured cameras, and none inside homes or businesses.
- No personal data: faces, plates, names, phone numbers or addresses.
- Respect each site's terms and `robots.txt`. One simple request per URL, with a delay and the project's User-Agent.
- Every source needs an owner, a verified date, and a terms link if the site publishes terms.
- Official public pages can be `approved` for the map because we only link to them. If it is not clear that a page is official and public, use `needs_review`.
- `reuse` is separate from `status`. It says what the source's terms let people do with its content: `libre_uso`, `restricted` (for example non-commercial only) or `unknown`.
- Code is MIT, data is CC BY 4.0.

## Next steps

1. [ ] Metrorrey: `nl.gob.mx` blocks robots. Mark it "verified manually" only **after the owner has checked it in a browser**. Until then it stays `needs_review`. Its marker shares INEGI's coordinates, so move it when approving it.
2. [x] Add the `reuse` column.
3. [x] Add the SIMA air quality stations with real coordinates, only from `aire.nl.gob.mx` (15 stations, read from the official station map on 2026-12-09).
