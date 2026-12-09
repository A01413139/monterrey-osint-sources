#!/usr/bin/env python3
"""Check every URL in sources.csv and mark dead ones.

Rules this script follows (see README, "Ethics and legal"):
- One simple GET request per URL, nothing else is downloaded or stored.
- A delay between requests.
- A clear User-Agent with a link to this project.
- robots.txt is read once per host and respected; disallowed URLs are skipped.

Usage:
    python check_links.py [path/to/sources.csv] [--delay SECONDS]
"""

import argparse
import csv
import datetime as dt
import ssl
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
from urllib.parse import urlsplit

USER_AGENT = (
    "monterrey-osint-sources-linkcheck/1.0 "
    "(+https://github.com/A01413139/monterrey-osint-sources)"
)
TIMEOUT = 20
EXTRA_COLUMNS = ["link_status", "last_checked"]


def fetch(url):
    """One GET request. Returns (http_status or None, error text)."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            resp.read(1024)  # read a little, then close; nothing is saved
            return resp.status, ""
    except urllib.error.HTTPError as e:
        return e.code, ""
    except urllib.error.URLError as e:  # DNS, TLS, refused...
        if isinstance(e.reason, ssl.SSLCertVerificationError):
            # Server answered but its certificate chain is incomplete for Python.
            # Browsers usually fix this themselves, so this is not a dead link.
            return "tls", str(e.reason.verify_message)[:80]
        return None, str(e.reason)[:80]
    except Exception as e:  # timeout and anything else
        return None, type(e).__name__


def robots_for(host_url, cache):
    """Fetch and parse robots.txt once per scheme+host."""
    if host_url in cache:
        return cache[host_url]
    rp = urllib.robotparser.RobotFileParser()
    status, _ = None, ""
    req = urllib.request.Request(host_url + "/robots.txt", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            rp.parse(resp.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        status = e.code
        if status in (401, 403):
            rp.disallow_all = True  # same convention as the standard library
        else:
            rp.allow_all = True  # no robots.txt: nothing is disallowed
    except Exception:
        rp.allow_all = True
    cache[host_url] = rp
    return rp


def classify(status, error):
    if status == "tls":
        return f"tls_error ({error})"
    if status is None:
        return f"dead ({error})"
    if 200 <= status < 400:
        return "ok"
    if status in (401, 403, 429):
        return f"blocked ({status})"  # the site refuses bots; not proof it is dead
    return f"dead ({status})"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv_path", nargs="?", default="sources.csv")
    ap.add_argument("--delay", type=float, default=3.0, help="seconds between requests")
    args = ap.parse_args()

    with open(args.csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames)
        rows = list(reader)
    for col in EXTRA_COLUMNS:
        if col not in fields:
            fields.append(col)

    robots_cache = {}
    today = dt.date.today().isoformat()
    dead = 0
    for i, row in enumerate(rows):
        url = row["url"].strip()
        parts = urlsplit(url)
        host_url = f"{parts.scheme}://{parts.netloc}"
        new_host = host_url not in robots_cache
        rp = robots_for(host_url, robots_cache)
        if new_host:
            time.sleep(args.delay)

        if not rp.can_fetch(USER_AGENT, url):
            row["link_status"] = "skipped (robots.txt)"
        else:
            status, error = fetch(url)
            row["link_status"] = classify(status, error)
            time.sleep(args.delay)
        row["last_checked"] = today
        if row["link_status"].startswith("dead"):
            dead += 1
        print(f"[{i + 1}/{len(rows)}] {row['link_status']:<22} {url}")

    with open(args.csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\n{len(rows)} URLs checked, {dead} dead.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
