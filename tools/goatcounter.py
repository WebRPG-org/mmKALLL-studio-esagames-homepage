#!/usr/bin/env python3
"""Adds the GoatCounter snippet to every .html page in the repo that doesn't have it yet.

Run by .github/workflows/goatcounter.yml on every push, so new pages and redeployed games get it automatically.
To leave a page out, put <!-- no-goatcounter --> anywhere in it.
The path setting drops the query string, so links with private parameters (e.g. ?art=) never reach the stats.
"""
import pathlib, sys

SNIPPET = """<!-- GoatCounter (added by tools/goatcounter.py) -->
<script>window.goatcounter = { path: function (p) { return p.split('?')[0] } }</script>
<script data-goatcounter="https://studioesagames.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
"""

root = pathlib.Path(__file__).resolve().parent.parent
changed = []
for f in sorted(root.rglob('*.html')):
    if '.git' in f.parts or 'node_modules' in f.parts: continue
    s = f.read_text(encoding='utf-8')
    if 'data-goatcounter=' in s or 'no-goatcounter' in s: continue
    i = s.lower().find('</head>')
    if i < 0: print('no </head>, skipped:', f.relative_to(root)); continue
    f.write_text(s[:i] + SNIPPET + s[i:], encoding='utf-8')
    changed.append(str(f.relative_to(root)))
print('\n'.join('added: ' + c for c in changed) or 'all pages already have GoatCounter')
sys.exit(0)
