// Esri imagery without temporary commits (2026-12-29): run in a browser-pane tab at
// https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer with the viewport at 800x600.
// BUILD draws the z-level tiles for a bbox on one canvas; SHOW(ox, oy) slides it so a full-size screenshot (scale 1)
// captures one 800x600 piece. Screenshots land in the workspace tool-results folder; paste them back together
// at the same offsets (main.jpg) and record {z, X0, Y0} in main.json. SHOT(lat, lon, z) centres a close-up:
// its georeference is {z, X0: X0 + ox/256, Y0: Y0 + oy/256} for ge/grid.py.
window.tx=(lon,z)=>(lon+180)/360*2**z; window.ty=(lat,z)=>(1-Math.log(Math.tan(lat*Math.PI/180)+1/Math.cos(lat*Math.PI/180))/Math.PI)/2*2**z;
window.BUILD=async function(n,w,s,e,z){const X0=Math.floor(tx(w,z)),X1=Math.floor(tx(e,z)),Y0=Math.floor(ty(n,z)),Y1=Math.floor(ty(s,z));
document.body.innerHTML='';document.body.style.cssText='margin:0;overflow:hidden;background:#000';document.documentElement.style.overflow='hidden';
const c=document.createElement('canvas');c.width=(X1-X0+1)*256;c.height=(Y1-Y0+1)*256;c.style.cssText=`position:fixed;left:0;top:0;width:${c.width}px;height:${c.height}px;image-rendering:pixelated`;document.body.appendChild(c);const g=c.getContext('2d');const ps=[];let bad=0;
for(let x=X0;x<=X1;x++)for(let y=Y0;y<=Y1;y++)ps.push(fetch(`/ArcGIS/rest/services/World_Imagery/MapServer/tile/${z}/${y}/${x}`).then(r=>r.blob()).then(createImageBitmap).then(b=>g.drawImage(b,(x-X0)*256,(y-Y0)*256)).catch(()=>bad++));
await Promise.all(ps);window.CV=c;return {z,X0,Y0,w:c.width,h:c.height,bad,dpr:devicePixelRatio,iw:innerWidth,ih:innerHeight};};
window.SHOW=(ox,oy)=>{CV.style.left=(-ox)+'px';CV.style.top=(-oy)+'px';return [ox,oy];};
window.SHOT=async(lat,lon,z)=>{const d=0.004;const m=await BUILD(lat+d,lon-d,lat-d,lon+d,z);const px=Math.round(tx(lon,z)*256-m.X0*256-400),py=Math.round(ty(lat,z)*256-m.Y0*256-300);SHOW(px,py);return {...m,ox:px,oy:py};};
// Imagery date: fetch('https://services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/identify?geometry=LON,LAT&geometryType=esriGeometryPoint&sr=4326&layers=all&tolerance=1&mapExtent=...&imageDisplay=800,600,96&returnGeometry=false&f=json')
