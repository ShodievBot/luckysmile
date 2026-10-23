#!/usr/bin/env python3
"""Tells Bing/Yandex (IndexNow) about all site URLs. Run after a production deploy."""
import json, re, sys, urllib.request
from pathlib import Path
HERE = Path(__file__).parent
key = (HERE / "indexnow-key.txt").read_text().strip()
site = re.search(r'SITE = "([^"]+)"', (HERE / "_content" / "shared.py").read_text()).group(1)
urls = re.findall(r"<loc>([^<]+)</loc>", (HERE / "sitemap.xml").read_text())
body = json.dumps({"host": site.split("//")[1], "key": key, "keyLocation": f"{site}/{key}.txt", "urlList": urls}).encode()
for endpoint in ["https://api.indexnow.org/indexnow", "https://yandex.com/indexnow"]:
    req = urllib.request.Request(endpoint, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        print(endpoint, urllib.request.urlopen(req, timeout=30).status, f"({len(urls)} urls)")
    except urllib.error.HTTPError as e:
        print(endpoint, e.code, e.read()[:200])
