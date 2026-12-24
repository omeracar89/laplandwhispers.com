// Piirtää etusivun reittikartan: npm i world-atlas@2 d3-geo@3 topojson-client@3 && node map.mjs. Tulos map.svg viedään index.html:ään.
import {geoConicConformal,geoPath,geoInterpolate} from 'd3-geo';import {feature,mesh} from 'topojson-client';import fs from 'fs';
const W=640,H=820,w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const pr=geoConicConformal().parallels([48,66]).rotate([-12,0]).fitExtent([[0,0],[W,H]],{type:'MultiPoint',coordinates:[[-9,50],[35,60],[5,46.6],[15,46.6],[22,73.6]]}).clipExtent([[-2,-2],[W+2,H+2]]);
const path=geoPath(pr).digits(1);
const P={lon:[-.12,51.5],par:[2.35,48.85],ams:[4.9,52.37],fra:[8.68,50.11],zrh:[8.54,47.38],hel:[24.94,60.17],tos:[18.92,69.68],ivl:[27.41,68.61],kil:[20.79,69.05],ina:[27.03,68.91]};
const xy=Object.fromEntries(Object.entries(P).map(([k,v])=>[k,pr(v).map(n=>+n.toFixed(1))]));
const arc=(a,b,k)=>{const[x,y]=xy[a],[u,v]=xy[b],mx=(x+u)/2+(v-y)*k,my=(y+v)/2-(u-x)*k;return `M${x} ${y}Q${mx.toFixed(1)} ${my.toFixed(1)} ${u} ${v}`};
const land=path(feature(w,w.objects.land)),bor=path(mesh(w,w.objects.countries,(a,b)=>a!==b));
const L=(k,t,dx,dy,an='start',c='')=>`<text${c?` class="${c}"`:''} x="${(xy[k][0]+dx).toFixed(0)}" y="${(xy[k][1]+dy).toFixed(0)}" text-anchor="${an}">${t}</text>`;
const dot=(k,r=4.5,c='')=>`<circle${c?` class="${c}"`:''} cx="${xy[k][0]}" cy="${xy[k][1]}" r="${r}"/>`;
const svg=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Map: direct winter flights to Tromsø for Kilpisjärvi and to Ivalo for Inari">
<path class="land" d="${land}"/><path class="bor" d="${bor}"/>
<path class="rk" d="${['lon','par','ams','fra','hel'].map(c=>arc(c,'tos',c==='hel'?.14:.16)).join('')}"/>
<path class="ri" d="${['lon','par','ams','fra','zrh','hel'].map(c=>arc(c,'ivl',c==='hel'?-.1:-.17)).join('')}"/>
<g class="pts">${['lon','par','ams','fra','zrh','hel','tos','ivl'].map(k=>dot(k)).join('')}${dot('kil',8,'k')}${dot('ina',8,'i')}</g>
${L('lon','London',-12,6,'end')}
${L('par','Paris',-12,8,'end')}
${L('ams','Amsterdam',-12,-10,'end')}
${L('fra','Frankfurt',14,20)}
${L('zrh','Zurich',14,10)}
${L('hel','Helsinki',-12,20,'end')}
${L('tos','Tromsø',-13,2,'end')}
${L('ivl','Ivalo',13,16)}
<path class="lead" d="M${xy.kil[0]} ${xy.kil[1]-10}V${xy.kil[1]-46}M${xy.ina[0]} ${xy.ina[1]-10}V${xy.ina[1]-39}"/>
${L('kil','Kilpisjärvi',10,-54,'end','big')}
${L('ina','Inari',-8,-47,'start','big')}
</svg>`;
fs.writeFileSync('map.svg',svg);console.log(svg.length,JSON.stringify(xy));
