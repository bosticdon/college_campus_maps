# usage: landing_add.py <school id> <code> <work dir> <readme name>
import json, sys, re
sid, code, wd, rname = sys.argv[1:5]
V = json.load(open(wd + '/venues_landing.json'))   # [{id,n,s:[...]}]
P = json.load(open(wd + '/photos.json')); names = {v['id']: v['n'] for v in V}
vn = json.load(open(wd + '/venue_names.json'))
out = [{'n': p['n'], 'venue': p['venue'], 'folder': p['venue'] + '|' + p['folder'], 'place': [vn[p['venue']], p['folder']], 'cap': p['cap'], 't': p['t'], 'gps': 'lat' in p} for p in P]
json.dump(out, open('/home/claude/scripts/photos_%s.json' % code, 'w'), ensure_ascii=False)
L = open('/home/claude/scripts/landing.src.html').read()
old = re.search(r"  \{id:'%s', n:'[^']*', u:'[^']*', c:'[^']*'\},?\n" % re.escape(sid), L).group(0)
tail = ',\n' if old.endswith(',\n') else '\n'
vs = ', '.join("{id:'%s', n:'%s', s:%s}" % (v['id'], v['n'].replace("'", "\\'"), json.dumps(v['s']).replace('"', "'")) for v in V)
ent = old[:len(old) - len(tail) - 1] + ", live:true, img:'schools/%s/preview.jpg',\n   venues:[%s]}" % (sid, vs) + tail
L = L.replace(old, ent)
U = code.upper()
if '{{PHOTOS_%s}}' % U not in L: L = L.replace('}};\n', '}}, %s: {{PHOTOS_%s}}};\n' % (sid, U), 1) if False else L.replace(', tennessee: {{PHOTOS_TN}}', ', tennessee: {{PHOTOS_TN}}, %s: {{PHOTOS_%s}}' % (sid, U)) if sid=='texas' else L.replace('{{PHOTOS_TX}}', '{{PHOTOS_TX}}, %s: {{PHOTOS_%s}}' % (sid, U)) if sid=='texasam' else L.replace('{{PHOTOS_TA}}', '{{PHOTOS_TA}}, %s: {{PHOTOS_%s}}' % (sid, U))
open('/home/claude/scripts/landing.src.html', 'w').write(L)
B = open('/home/claude/scripts/build_landing.py').read()
k = ".replace('{{PHOTOS_%s}}', open('/home/claude/scripts/photos_%s.json').read())" % (U, code)
if k not in B:
    a = ".replace('{{PHOTOS_TN}}', open('/home/claude/scripts/photos_tn.json').read())"; assert a in B
    B = B.replace(a, a + k) if sid == 'texas' else B.replace(".replace('{{PHOTOS_%s}}'" % ('TX' if sid=='texasam' else 'TA'), k + ".replace('{{PHOTOS_%s}}'" % ('TX' if sid=='texasam' else 'TA'), 1)
    open('/home/claude/scripts/build_landing.py', 'w').write(B)
R = open('/home/claude/college_campus_maps/README.md').read()
line = "| `schools/%s/` | %s 3D map (same layout as UGA) |\n" % (sid, rname)
if line not in R:
    a = "| `tools/` |"; R = R.replace(a, line + a, 1); open('/home/claude/college_campus_maps/README.md', 'w').write(R)
print('ok', sid, len(out))
