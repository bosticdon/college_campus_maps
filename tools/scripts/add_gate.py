# Put the sign-in screen first in <head> of every page in the repo (safe to run again)
import os, sys, re
root = sys.argv[1]
for d, _, fs in os.walk(root):
    if '.git' in d or os.path.relpath(d, root).split(os.sep)[0] == 'tools': continue
    for f in fs:
        if not f.endswith('.html') or f == 'privacy.html': continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8').read()
        if 'assets/gate.js' in s: continue
        rel = os.path.relpath(os.path.join(root, 'assets/gate.js'), d).replace(os.sep, '/')
        s2, n = re.subn(r'(<head[^>]*>)', r'\1\n<script src="%s"></script>' % rel, s, count=1)
        assert n == 1, p
        open(p, 'w', encoding='utf-8').write(s2); print('gated', os.path.relpath(p, root))
