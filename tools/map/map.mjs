// Piirtää etusivun reittikartat (Eurooppa ja Lappi): npm i world-atlas@2 d3-geo@3 topojson-client@3
// ja lataa ne_10m_roads, ne_10m_lakes ja ne_10m_lakes_europe (natural-earth-vector, geojson) tähän kansioon. node map.mjs -> maps.html
import {geoConicConformal,geoPath,geoDistance} from 'd3-geo';import {feature,mesh} from 'topojson-client';import fs from 'fs';
const J=f=>JSON.parse(fs.readFileSync(f)),atlas=n=>J(`node_modules/world-atlas/countries-${n}m.json`);
const setup=(W,H,pts,dg=1)=>{const pr=geoConicConformal().parallels([50,68]).rotate([pts.rot||-15,0]).fitExtent([[0,0],[W,H]],{type:'MultiPoint',coordinates:pts}).clipExtent([[-3,-3],[W+3,H+3]]);return[pr,geoPath(pr).digits(dg)]};
const f1=n=>+n.toFixed(1);
const text=(x,y,t,an='start',c='')=>`<text${c?` class="${c}"`:''} x="${Math.round(x)}" y="${Math.round(y)}" text-anchor="${an}">${t}</text>`;
const dot=([x,y],r,c='')=>`<circle${c?` class="${c}"`:''} cx="${f1(x)}" cy="${f1(y)}" r="${r}"/>`;
const plane=([x,y],a,c)=>`<path class="pl ${c}" transform="translate(${f1(x)} ${f1(y)}) rotate(${Math.round(a)})" d="M0-13c1.6 0 2.2 2.4 2.2 4.6v4L13 3v3L2.2 2.6v5L5.6 10.4v2.2L0 11l-5.6 1.6v-2.2L-2.2 7.6v-5L-13 6V3L-2.2-4.4v-4C-2.2-10.6-1.6-13 0-13z"/>`;
// ---- Europe
let out='';{
const W=560,H=760,w=atlas(50),pts=[[-8,50],[33,60],[5,46.4],[15,46.4],[22,71.4]];const[pr,p]=setup(W,H,pts,0);
const C={lon:[-.12,51.5],par:[2.35,48.85],ams:[4.9,52.37],fra:[8.68,50.11],zrh:[8.54,47.38],hel:[24.94,60.17]};
const q=[[18.2,70.1],[29,70.1],[18.2,67],[29,67]].map(pr),x0=Math.min(...q.map(a=>a[0])),x1=Math.max(...q.map(a=>a[0])),y0=Math.min(...q.map(a=>a[1])),y1=Math.max(...q.map(a=>a[1]));
const end={lon:.12,par:.27,ams:.42,fra:.57,zrh:.72,hel:.88};
const lines=Object.entries(C).map(([k,c])=>{const[a,b]=pr(c),u=x0+(x1-x0)*end[k],v=y1,m=k==='hel'?-.08:.09;return`M${f1(a)} ${f1(b)}Q${f1((a+u)/2+(v-b)*m)} ${f1((b+v)/2-(u-a)*m)} ${f1(u)} ${f1(v)}`}).join('');
const at=k=>pr(C[k]);const L=(k,t,dx,dy,an)=>text(at(k)[0]+dx,at(k)[1]+dy,t,an);
out+=`<svg class="eu" viewBox="0 0 ${W} ${H}" role="img" aria-label="Map: direct winter flights from Europe to Lapland">
<path class="land" d="${p(feature(w,w.objects.land))}"/><path class="bor" d="${p(mesh(w,w.objects.countries,(a,b)=>a!==b))}"/>
<path class="fl" d="${lines}"/>
<rect class="box" x="${f1(x0)}" y="${f1(y0)}" width="${f1(x1-x0)}" height="${f1(y1-y0)}"/>
${text((x0+x1)/2,y0-14,'Lapland','middle','big')}
${Object.keys(C).map(k=>dot(at(k),5)).join('')}
${L('lon','London',-12,6,'end')}
${L('par','Paris',-12,10,'end')}
${L('ams','Amsterdam',-10,-12,'end')}
${L('fra','Frankfurt',13,8)}
${L('zrh','Zurich',13,10)}
${L('hel','Helsinki',-12,22,'end')}
</svg>\n`;}
// ---- Lapland, with real roads
{const W=800,H=700,w=atlas(10);const[pr,p]=setup(W,H,Object.assign([[17.6,68.6],[30.1,68.6],[23,67.05],[23,70.15]],{rot:-23}));
const D={tos:[18.92,69.68],kil:[20.79,69.05],muo:[23.68,67.95],kar:[22.48,68.45],ktt:[24.85,67.7],ivl:[27.41,68.61],ina:[27.03,68.906]};
const near=g=>g.some(([x,y])=>x>16&&x<31&&y>66.3&&y<71),ls=[],e75=[];
for(const f of J('ne_10m_roads.geojson').features){const g=f.geometry;if(!g)continue;for(const l of g.type==='MultiLineString'?g.coordinates:[g.coordinates])if(near(l)){ls.push(l);if(f.properties.name==='4')e75.push(...l.map(String))}}
const N=[],E=[],grid={},cell=([x,y])=>Math.round(x*8)+','+Math.round(y*20),add=(a,b,d)=>{E[a].push([b,d]);E[b].push([a,d])};
for(const l of ls){let prev=-1;for(const c of l){const i=N.push(c)-1;E.push([]);(grid[cell(c)]??=[]).push(i);if(prev>=0)add(prev,i,geoDistance(N[prev],c));prev=i}}
for(const g of Object.values(grid))for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){const d=geoDistance(N[g[i]],N[g[j]]);if(d<9e-4)add(g[i],g[j],d*2)}
const snap=c=>N.reduce((b,n,i)=>{const d=geoDistance(n,c);return d<b[0]?[d,i]:b},[9,-1])[1];
const main=new Set(e75),snap75=c=>N.reduce((b,n,i)=>{const d=main.has(String(n))?geoDistance(n,c):9;return d<b[0]?[d,i]:b},[9,-1])[1];
const way=(a,b,sn=snap)=>{const s=sn(D[a]),t=sn(D[b]),dist=N.map(()=>1e9),from=[],open=new Set([s]);dist[s]=0;while(open.size){let u=-1;for(const i of open)if(u<0||dist[i]<dist[u])u=i;open.delete(u);if(u===t)break;for(const[v,d]of E[u])if(dist[u]+d<dist[v]){dist[v]=dist[u]+d;from[v]=u;open.add(v)}}
const r=[];for(let i=t;i!==undefined;i=from[i])r.push(N[i]);console.log(a,b,Math.round(dist[t]*6371),'km');return p({type:'LineString',coordinates:[D[a],...r.reverse(),D[b]]})};
const X=Object.fromEntries(Object.entries(D).map(([k,v])=>[k,pr(v)]));
const lakes=[...J('ne_10m_lakes.geojson').features,...J('ne_10m_lakes_europe.geojson').features].filter(f=>{const s=JSON.stringify(f.geometry).match(/\[(-?[\d.]+),(-?[\d.]+)/);return s&&+s[1]>17&&+s[1]<31&&+s[2]>66.5&&+s[2]<71});
const fly=(k,x,y,m,c)=>{const[u,v]=X[k],cx=(x+u)/2+(v-y)*m,cy=(y+v)/2-(u-x)*m,t=.42,bx=(1-t)**2*x+2*t*(1-t)*cx+t*t*u,by=(1-t)**2*y+2*t*(1-t)*cy+t*t*v,dx=2*(1-t)*(cx-x)+2*t*(u-cx),dy=2*(1-t)*(cy-y)+2*t*(v-cy);return`<path class="fl ${c}" d="M${x} ${y}Q${f1(cx)} ${f1(cy)} ${f1(u)} ${f1(v)}"/>${plane([bx,by],Math.atan2(dy,dx)*180/Math.PI+90,c)}`};
const T=(k,t,dx,dy,an,c)=>text(X[k][0]+dx,X[k][1]+dy,t,an,c);
console.log(JSON.stringify(X));
out+=`<svg class="la" viewBox="0 0 ${W} ${H}" role="img" aria-label="Map of Lapland: by road from Tromsø or Kittilä to Kilpisjärvi, and from Ivalo to Inari">
<path class="land" d="${p({type:'FeatureCollection',features:feature(w,w.objects.countries).features.filter(f=>['Norway','Sweden','Finland','Russia'].includes(f.properties.name)).flatMap(f=>f.geometry.type==='MultiPolygon'?f.geometry.coordinates.map(c=>({type:'Polygon',coordinates:c})):[f.geometry]).filter(g=>g.coordinates[0].some(([x,y])=>x>14&&x<33&&y>65&&y<72)).map(geometry=>({type:'Feature',geometry}))})}"/><path class="lake" d="${lakes.map(f=>p(f)).filter(Boolean).join('')}"/><path class="bor" d="${p(mesh(w,w.objects.countries,(a,b)=>a!==b))}"/>
${text(...pr([18.75,68.6]),'Norway','middle','ctry')}
${text(...pr([20.7,67.75]),'Sweden','middle','ctry')}
${text(...pr([25.9,67.95]),'Finland','middle','ctry')}
<path class="rd t" d="${way('tos','kil')}"/><path class="rd k" d="${way('ktt','kil')}"/><path class="rd i" d="${way('ivl','ina',snap75)}"/>
${fly('tos',4,430,.16,'t')}${fly('ktt',430,H-4,.1,'k')}${fly('ivl',760,H-4,-.1,'i')}
${dot(X.tos,7,'t')}${dot(X.ktt,7,'k')}${dot(X.ivl,7,'i')}${dot(X.kil,12,'t')}${dot(X.ina,12,'i')}
${T('tos','Tromsø',-6,-20,'middle','ap')}
${T('ktt','Kittilä',14,24,'start','ap')}
${T('ivl','Ivalo',-14,24,'end','ap')}
${T('kil','Kilpisjärvi',20,-8,'start','big')}
${T('ina','Inari',-20,-6,'end','big')}
${text((X.tos[0]+X.kil[0])/2+34,(X.tos[1]+X.kil[1])/2-6,'2–2.5 h','start','tm')}
${text(X.kar[0]+16,X.kar[1]-4,'3.5–4 h','start','tm')}
${text((X.ivl[0]+X.ina[0])/2+20,(X.ivl[1]+X.ina[1])/2+2,'50 min','start','tm')}
</svg>`;}
fs.writeFileSync('maps.html',out);console.log(out.length);
