import json
P=json.load(open('/home/claude/scripts/photos.tmp.json'))
s=open('/home/claude/scripts/landing.src.html').read().replace('{{PHOTOS}}', json.dumps(P, ensure_ascii=False)).replace('{{PHOTOS_AL}}', open('/home/claude/scripts/photos_al.json').read()).replace('{{PHOTOS_AR}}', open('/home/claude/scripts/photos_ar.json').read()).replace('{{PHOTOS_AU}}', open('/home/claude/scripts/photos_au.json').read()).replace('{{PHOTOS_FL}}', open('/home/claude/scripts/photos_fl.json').read()).replace('{{PHOTOS_KY}}', open('/home/claude/scripts/photos_ky.json').read()).replace('{{PHOTOS_LS}}', open('/home/claude/scripts/photos_ls.json').read()).replace('{{PHOTOS_OM}}', open('/home/claude/scripts/photos_om.json').read())
open('/home/claude/college_campus_maps/index.html','w').write(s)
