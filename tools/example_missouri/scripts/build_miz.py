import json, re
s = open('/home/claude/site_miz/index.src.html').read()
logo = open('/home/claude/skill/hawk-eye-design-system/assets/logos/HEI_Primary_Orange-White.svg').read()
logo = re.sub(r'<\?xml[^>]*\?>', '', logo).strip().replace('<svg', '<svg role="img" aria-label="Hawk-Eye"', 1)
P = json.load(open('/home/claude/miz/photos.json'))
order = ['hearnes','mizarena','box','sb','soccer','rack']
P = sorted(P, key=lambda r: order.index(r['venue']))
data = open('/home/claude/site_miz/streets.js').read() + open('/home/claude/site_miz/buildings.js').read() + open('/home/claude/site_miz/landcover.js').read()
open('/home/claude/site_miz/index.html', 'w').write(s.replace('{{LOGO}}', logo).replace('{{STREETS}}', data).replace('{{DATA}}', json.dumps(P, ensure_ascii=False)))
