#!/usr/bin/env python3
"""Compare the (method, path) set of openapi.json with the endpoints written in the HTML pages.

Usage: python3 tools/check_endpoints.py   (from the repo root)
Exit code 0 when both sets are identical and no stray /v1 paths or forbidden URL words are found.
"""
import glob, html, json, re, sys
from urllib.parse import urlparse

METHODS = ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS")
spec = json.load(open("openapi.json"))
prefix = urlparse(spec["servers"][0]["url"]).path.rstrip("/")          # "/v1"
api = {(m.upper(), prefix + p) for p, ops in spec["paths"].items() for m in ops if m.upper() in METHODS}

pair_re = re.compile(r"\b(%s)\s+(%s/[^\s\"'<>?#,;).]+)" % ("|".join(METHODS), re.escape(prefix)))
path_re = re.compile(r"(?<![\w.-])(%s/[^\s\"'<>?#,;).]+)|https?://[^/\s\"'<>]+(%s/[^\s\"'<>?#,;).]+)" % (re.escape(prefix), re.escape(prefix)))
api_paths = {p for _, p in api}

found, stray, bad_urls = {}, set(), []
for f in sorted(glob.glob("*.html")):
    raw = open(f, encoding="utf-8").read()
    text = html.unescape(re.sub(r"<[^>]+>", "", raw))
    for m, p in pair_re.findall(text):
        found.setdefault((m, p.rstrip(".")), set()).add(f)
    for a, b in path_re.findall(text):
        p = (a or b).rstrip(".")
        if p not in api_paths:
            stray.add((p, f))
    for href in re.findall(r'href="([^"]+)"', raw):
        if re.search(r"billing|pricing|plans", href, re.I) or href.startswith("/"):
            bad_urls.append((f, href))
for f in glob.glob("*.html"):
    if re.search(r"billing|pricing|plans", f, re.I):
        bad_urls.append((f, f))

html_set = set(found)
print("openapi.json: %d operations | HTML: %d distinct (method, path)" % (len(api), len(html_set)))
only_api, only_html = sorted(api - html_set), sorted(html_set - api)
for m, p in only_api:
    print("  only in openapi.json: %s %s" % (m, p))
for m, p in only_html:
    print("  only in HTML:         %s %s  (%s)" % (m, p, ", ".join(sorted(found[(m, p)]))))
for p, f in sorted(stray):
    print("  stray path not in spec: %s (%s)" % (p, f))
for f, h in bad_urls:
    print("  bad link (forbidden word or absolute path): %s -> %s" % (f, h))
ok = not (only_api or only_html or stray or bad_urls)
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
