import shutil, os
src = '/home/claude/site_scu'; dst = '/home/claude/college_campus_maps/schools/southcarolina'
ky = open('/home/claude/college_campus_maps/schools/kentucky/index.html').read()
css = ky[ky.index('\n.tgc{'):ky.index('</style>')]
js = ky[ky.index('/* ---------- volleyball training game pop-up'):ky.index('/* ---------- guided tour')]
s = open(src + '/index.html').read()
s = s.replace('</style>', css + '</style>', 1)
a = '/* ---------- guided tour'; assert s.count(a) == 1; s = s.replace(a, js + a)
a = "'<p class=\"note\" style=\"padding-top:0\">' + esc(v.intro) + '</p>' +"; assert s.count(a) == 1; s = s.replace(a, 'tgHTML(v) + ' + a)
if os.path.exists(dst): shutil.rmtree(dst)
os.makedirs(dst); open(dst + '/index.html', 'w').write(s)
for d in ('p', 'g'):
    if os.path.exists(src + '/' + d): shutil.copytree(src + '/' + d, dst + '/' + d)
print('installed', len(s))
