#!/usr/bin/env python3
"""Meldet URLs von tradexag.ch per IndexNow (Bing, Yandex, Seznam u. a.).

Erst NACH dem Live-Gang aufrufen (GitHub Pages hat gebaut):
  python3 tools/blog/indexnow.py                # Startseite, Blog, alle Beiträge, llms.txt
  python3 tools/blog/indexnow.py <url> [<url>]  # nur diese URLs
Der Schlüssel liegt als <schlüssel>.txt im Repo-Wurzelverzeichnis (öffentlich, so will es IndexNow).
Nur Standardbibliothek.
"""
import glob, json, os, re, sys, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HOST = 'tradexag.ch'
SITE = 'https://' + HOST

dateien = [f for f in glob.glob(os.path.join(ROOT, '*.txt')) if re.fullmatch(r'[0-9a-f]{32}\.txt', os.path.basename(f))]
if len(dateien) != 1:
    sys.exit('FEHLER: genau eine IndexNow-Schlüsseldatei <32 hex>.txt im Wurzelverzeichnis erwartet')
key = os.path.basename(dateien[0])[:-4]

urls = sys.argv[1:]
if not urls:
    slugs = sorted(d for d in os.listdir(os.path.join(ROOT, 'blog')) if os.path.isfile(os.path.join(ROOT, 'blog', d, 'index.html')))
    urls = [SITE + '/', SITE + '/blog/', SITE + '/llms.txt'] + [f'{SITE}/blog/{s}/' for s in slugs]

body = json.dumps({'host': HOST, 'key': key, 'keyLocation': f'{SITE}/{key}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print('IndexNow:', r.status, f'({len(urls)} URLs)')
except urllib.error.HTTPError as e:
    sys.exit(f'IndexNow: HTTP {e.code} {e.read().decode(errors="replace")[:200]}')
except urllib.error.URLError as e:
    sys.exit(f'IndexNow: {e.reason}')
