# monterrey-osint-sources

A curated list of official, public information sources about Monterrey, Nuevo León, with a link checker and a simple map.

- **Map:** https://a01413139.github.io/monterrey-osint-sources/
- **Data:** [`sources.csv`](sources.csv)
- **Link checker:** [`check_links.py`](check_links.py)

## sources.csv

| Column | Meaning |
|---|---|
| `name` | Source name |
| `type` | Kind of source (statistics, open_data, air_quality, weather, ...) |
| `url` | Official page. We link only; we never copy or rehost content. |
| `lat`, `lon` | Approximate marker location (owner's seat, or city center for national sources) |
| `source_owner` | Institution responsible for the source |
| `terms_url` | Link to the source's terms of use or license. Empty if none was found. |
| `reuse` | What the source's terms allow for its content: `libre_uso` (open use, usually with credit), `restricted` (for example non-commercial only, or rights reserved) or `unknown` (no clear terms found) |
| `verified_on` | Date the source and its terms were last reviewed by a person |
| `status` | `approved` or `needs_review`. Only `approved` sources appear on the map. |
| `link_status` | Written by `check_links.py`: `ok`, `dead (...)`, `blocked (...)` or `skipped (robots.txt)` |
| `last_checked` | Date of the last automated link check |
| `notes` | Why a source is approved or still under review |

`terms_url` and `status` go beyond the original column list because rules 7 and 9 below require them.

## Checking links

Needs Python 3.9+ and no extra packages.

```
python check_links.py            # updates sources.csv in place
python check_links.py --delay 5  # slower
```

It reads each host's `robots.txt` once, skips any URL it disallows, then sends **one** GET request per URL with a 3-second delay and this User-Agent:

```
monterrey-osint-sources-linkcheck/1.0 (+https://github.com/A01413139/monterrey-osint-sources)
```

A GitHub Action ([`.github/workflows/check-links.yml`](.github/workflows/check-links.yml)) runs the same check every Monday at 13:00 UTC and commits `sources.csv` if any status changed. It can also be run by hand from the Actions tab.

`blocked (403)` means the site refuses automated requests. That is not proof the site is dead, and the source should not be scraped.

`tls_error (...)` means the server answered but sent an incomplete certificate chain that Python could not verify. Browsers usually complete the chain themselves, so the link is not counted as dead; open it in a browser to confirm.

## Adding a source

1. Confirm it is official or clearly public (government, city, state, university, open data portal).
2. Look for its terms of use or license. Put the link in `terms_url` and set `reuse`; if there are no clear terms, use `unknown`.
3. Set `verified_on` to today. Official public pages that follow every rule below can be `approved`, because we only link to them. Otherwise use `needs_review`.

## Ethics and legal

These rules apply to everything in this repository:

1. Only official or clearly public sources: government, city, state, universities, official open data portals.
2. No private cameras, no exposed or unsecured cameras (like Insecam), no cameras inside homes or businesses.
3. Do not copy or rehost video streams or images. Only link to the official page.
4. Respect each site's terms of use and robots.txt. If a site says no scraping, do not scrape it.
5. The check script only does one simple request per URL, with a delay between requests and a clear User-Agent with the project's GitHub link.
6. No personal data: no faces, plates, names, phone numbers or addresses of people.
7. Every source in the CSV needs an owner, a verified date, and a link to its terms or license. If the site publishes no terms, `terms_url` stays empty and `reuse` is `unknown`.
8. This README keeps this section, and the repository is licensed MIT for code and CC BY 4.0 for data.
9. Official public pages can be shown on the map because we only link to them. If it is not clear that a source is official and public, it is marked `needs_review` and is not shown on the map.

## License

- **Code** (`check_links.py`, `index.html`): MIT, see [`LICENSE`](LICENSE).
- **Data** (`sources.csv`): CC BY 4.0, see [`LICENSE-DATA`](LICENSE-DATA). This covers the list itself (names, links, notes). The content behind each link belongs to its owner and keeps that owner's terms.

Map tiles © OpenStreetMap contributors.
