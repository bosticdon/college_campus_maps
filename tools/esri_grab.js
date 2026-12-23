// Run with javascript_exec in a browser-pane tab open at https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer
// Packs Esri World Imagery tiles into one binary: a 4096-byte JSON header {name:{z,X0,Y0,w,h,off,len}} followed by the JPEGs.
// Keep each pack under ~1.6 MB of base64 (Chrome URL limit): split the main area in two and do close-ups two at a time.
// Unpack and reproject in Python: see tools/example_southcarolina/ge/mosaic.py and grid.py.
const tx=(lon,z)=>(lon+180)/360*2**z, ty=(lat,z)=>(1-Math.log(Math.tan(lat*Math.PI/180)+1/Math.cos(lat*Math.PI/180))/Math.PI)/2*2**z;
async function grab(n,w,s,e,z,q){const X0=Math.floor(tx(w,z)),X1=Math.floor(tx(e,z)),Y0=Math.floor(ty(n,z)),Y1=Math.floor(ty(s,z));
 const c=document.createElement('canvas');c.width=(X1-X0+1)*256;c.height=(Y1-Y0+1)*256;const g=c.getContext('2d');const ps=[];
 for(let x=X0;x<=X1;x++)for(let y=Y0;y<=Y1;y++)ps.push(fetch(`/ArcGIS/rest/services/World_Imagery/MapServer/tile/${z}/${y}/${x}`).then(r=>r.blob()).then(createImageBitmap).then(b=>g.drawImage(b,(x-X0)*256,(y-Y0)*256)));
 await Promise.all(ps);const b=await new Promise(r=>c.toBlob(r,'image/jpeg',q));return {meta:{z,X0,Y0,w:c.width,h:c.height},buf:new Uint8Array(await b.arrayBuffer())};}
const pack=async(jobs)=>{const parts=[],hdr={};let off=0;
 for(const j of jobs){const r=await grab(...j.slice(1));hdr[j[0]]={...r.meta,off,len:r.buf.length};off+=r.buf.length;parts.push(r.buf);}
 const u=new Uint8Array(await new Blob([JSON.stringify(hdr).padEnd(4096,' '),...parts]).arrayBuffer());
 let b='';for(let i=0;i<u.length;i+=8192)b+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(b);};
// Example (South Carolina, north half of the main area at z17, JPEG quality .75):
// const a = await pack([['main_n',33.9989,-81.0455,33.9900,-81.0185,17,.75]]);
