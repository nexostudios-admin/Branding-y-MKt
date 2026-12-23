// Sistema compartido: componentes, estilos y logo. Cada pieza sale en horizontal (h) y vertical (v).
const fs=require('fs'),path=require('path');
const C='#22e6ff',R='#ff3dbb',Y='#ffd83d',Z='#ff4444',N='#07060f',W='#ffffff';
const D2='M70 118A78 78 0 1 1 212 158L70 330H232',D4='M392 330V46L262 236H440';
const neon=(d,c,w)=>[[5,.05],[3.4,.08],[2.2,.16]].map(([m,o])=>`<path d="${d}" stroke="${c}" stroke-width="${w*m}" opacity="${o}"/>`).join('')+`<path d="${d}" stroke="${c}" stroke-width="${w}"/><path d="${d}" stroke="#fff" stroke-width="${w*.3}" opacity=".9"/>`;
const line=(d,c,w)=>`<path d="${d}" stroke="${c}" stroke-width="${w}"/>`;
const pt=(r,i)=>{const a=(i/24)*2*Math.PI-Math.PI/2;return[500+r*Math.cos(a),500+r*Math.sin(a)].map(x=>+x.toFixed(1))};
const st=i=>i<18?C:i<22?Y:Z;
// iso(): isotipo. col = color fijo, o null para la versión neón a color
const isoIn=(col,lit=24,offc='#2a2445')=>Array.from({length:24},(_,i)=>{const d=`M${pt(360,i+.5)}L${pt(455,i+.5)}`;return i>=lit?line(d,offc,24):col?line(d,col,34):neon(d,st(i),20)}).join('')+`<g transform="translate(${500-255*1.28} ${500-188*1.28}) scale(1.28)">${col?line(D2,col,42)+line(D4,col,42):neon(D2,R,22)+neon(D4,R,22)}</g>`;
const iso=(col,w,lit,offc)=>`<svg viewBox="0 0 1000 1000" style="width:${w};aspect-ratio:1;display:block;overflow:visible" fill="none" stroke-linecap="round" stroke-linejoin="round">${isoIn(col,lit,offc)}</svg>`;
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
const POS={a:[12,0,1],g:[12,48,1],d:[12,96,1],f:[0,6,0],b:[56,6,0],e:[0,54,0],c:[56,54,0]};
const seg=(t,c,h,off='rgba(255,255,255,.08)')=>{let x=0,o='';for(const ch of t){if(ch===':'){o+=`<rect x="${x+2}" y="32" width="11" height="11" fill="${c}"/><rect x="${x+2}" y="68" width="11" height="11" fill="${c}"/>`;x+=30;continue}for(const k in POS){const[a,b,hz]=POS[k],px=x+a,py=b;const p=hz?`${px},${py+6} ${px+6},${py} ${px+44},${py} ${px+50},${py+6} ${px+44},${py+12} ${px+6},${py+12}`:`${px+6},${py+2} ${px+12},${py+8} ${px+12},${py+42} ${px+6},${py+48} ${px},${py+42} ${px},${py+8}`;o+=`<polygon points="${p}" fill="${SEG[ch].includes(k)?c:off}"/>`}x+=86}return `<svg viewBox="0 0 ${x-14} 110" style="height:${h}px;display:block;max-width:100%">${o}</svg>`};
const lockup=(col,size,txt='HS PARA<br>VENDER')=>`<div class="lock" style="--s:${size}px;color:${col||W}">${iso(col,'2.5em')}<b>${txt}</b></div>`;
// Componentes
const rows=(a,c='')=>`<div class="rows ${c}">${a.map(x=>`<div><b>${x[0]}</b><span>${x[1]}</span></div>`).join('')}</div>`;
const cards=(a,n=3,c='')=>`<div class="cards n${n} ${c}">${a.map(x=>`<div style="border-color:${x[2]||'#5a4f8c'}"><b style="color:${x[2]||'#fff'}">${x[0]}</b><span>${x[1]}</span></div>`).join('')}</div>`;
const table=(hd,rs,cols)=>`<div class="tb ${hd.length==4&&/^\S+ 2/.test(cols)?"desc":""}" style="--c:${cols}"><div class="th">${hd.map(x=>`<span>${x}</span>`).join('')}</div>${rs.map(r=>`<div>${r.map((x,i)=>`<span data-h="${hd[i]}">${x}</span>`).join('')}</div>`).join('')}</div>`;
const steps=a=>`<div class="steps">${a.map(x=>`<div><b>${x[0]}</b><strong>${x[1]}</strong><span>${x[2]}</span></div>`).join('')}</div>`;
const lead=t=>`<p class="lead">${t}</p>`,note=t=>`<p class="note">${t}</p>`;
// Páginas: S = escena a pantalla completa, F = página gráfica
const S=(img,h,body,o={})=>({img,h,body,...o}),F=(h,body,o={})=>({h,body,flat:1,...o});
const cover=(img,sub,o={})=>({cover:1,img,sub,...o});
const contact=(img,h,body,o={})=>S(img,h,body+`<div class="fo"><b>Fabricio Ortega</b><a href="https://wa.me/5491173681188">WhatsApp +54 9 11 7368-1188</a><a href="https://www.instagram.com/fabbenok">@fabbenok</a></div><div class="ct"><img src="../img/nexo.png"><p><b>@nexo.studios.ar</b><br>www.nexostudios.com.ar<br>Hipólito Yrigoyen 4716, San Martín</p></div>`,{...o,nf:1});
const render=(p,i,name)=>{const n=String(i+1).padStart(2,'0');
 if(p.cover)return `<section class="cover"><img class="bg" src="../img/${p.img}.jpg" style="object-position:${p.fx||'50%'} 50%"><div class="sh"></div><div class="ctop"><img src="../img/nexo.png"><p>Una idea original de<br><b>Fabricio Ortega</b></p></div><div class="ctit"><h1>24 HS PARA VENDER</h1><p>${p.sub}</p></div></section>`;
 const ft=p.nf?'':`<footer><span>24 hs para vender · ${name}</span><span>${n}</span></footer>`;
 if(p.flat)return `<section class="flat ${p.c||''}"><div class="in"><h1 class="${p.hs||''}">${p.h}</h1>${p.body}</div>${ft}</section>`;
 return `<section class="scene ${p.wide?'wide':''} ${p.side||''} ${p.c||''}"><div class="pic"><img class="bg" src="../img/${p.img}.jpg" style="--fx:${p.fx||'78%'};--dx:${p.dx||'0%'}"><div class="sh"></div></div><div class="in"><h1 class="${p.hs||''}">${p.h}</h1>${p.body}</div>${ft}</section>`};
const css=`@font-face{font-family:A;src:url(../fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact}body{font:400 32px/1.36 A;color:#fff;--bg:#030308}
section{position:relative;overflow:hidden;background:var(--bg);break-after:page}section:last-child{break-after:auto}img{display:block}
h1{font-weight:900;font-stretch:125%;font-size:88px;line-height:.99;letter-spacing:-.03em;text-wrap:balance}h1.s{font-size:70px}h1.xl{font-size:118px}h2{font-weight:900;font-stretch:125%;font-size:40px;letter-spacing:-.02em;margin-bottom:12px}
.lead{font-size:36px;line-height:1.34}.note{font-size:25px;line-height:1.4;color:#c4bedb}a{color:${C}}
.fo{display:flex;flex-direction:column;gap:4px;font-size:34px;line-height:1.3}.fo b{font-size:42px;font-weight:900;font-stretch:112%}.fo a{color:inherit;text-decoration:none;font-weight:700}
footer{position:absolute;left:96px;right:96px;bottom:36px;display:flex;justify-content:space-between;font-size:22px;font-weight:600;opacity:.7}
.in{position:absolute;display:flex;flex-direction:column;gap:30px}.bg{position:absolute;object-fit:cover}.sh{position:absolute;inset:0}
.rows>div{display:grid;grid-template-columns:210px 1fr;gap:26px;padding:18px 0;border-top:2px solid rgba(255,255,255,.35);font-size:31px;line-height:1.28}.rows b{font-weight:800}.rows.w>div{grid-template-columns:340px 1fr;font-size:33px}
.cards{display:grid;gap:22px}.cards.n2{grid-template-columns:1fr 1fr}.cards.n3{grid-template-columns:repeat(3,1fr)}.cards.n4{grid-template-columns:repeat(4,1fr)}.cards>div{border:4px solid;border-radius:18px;padding:32px 30px}.cards b{display:block;font-size:40px;font-weight:900;font-stretch:112%;line-height:1.06;margin-bottom:14px}.cards span{font-size:31px;line-height:1.3;display:block}
.tb>div{display:grid;grid-template-columns:var(--c);gap:24px;padding:19px 0;border-top:2px solid #4a4175;font-size:31px;line-height:1.25;align-items:baseline}.tb .th{border:0;font-size:25px;color:#c4bedb;padding-top:0}.tb span:first-child{font-weight:800}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:22px}.steps>div{border-top:6px solid ${C};padding-top:18px}.steps b{display:block;font-size:46px;font-weight:900;font-stretch:115%;color:${C};line-height:1.1}.steps strong{display:block;font-size:34px;font-weight:800;line-height:1.15;margin:8px 0}.steps span{font-size:29px;line-height:1.28;display:block;color:#ddd8ee}
.ct{display:flex;gap:40px;align-items:center;font-size:28px;margin-top:20px}.ct img{width:270px}
.lock{font-size:calc(var(--s)*var(--lk,1));display:inline-flex;align-items:center;gap:.32em;line-height:.88}.lock b{font-weight:900;font-stretch:125%;letter-spacing:-.035em;white-space:nowrap}
.cover .bg{inset:0;width:100%;height:100%}.cover .sh{background:linear-gradient(0deg,rgba(3,3,8,.94) 0,rgba(3,3,8,.55) 24%,rgba(3,3,8,0) 42%),linear-gradient(180deg,rgba(3,3,8,.88) 0,rgba(3,3,8,0) 20%)}.ctop{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;font-size:28px;text-align:right}.ctop img{width:270px;height:75px}.ctit{position:absolute;left:80px;right:80px;bottom:52px}.ctit h1{line-height:.95}.ctit p{font-size:44px;font-weight:600;margin-top:16px;line-height:1.2}
.gold h1,.gold .rows b{color:#f3c877}.light{--bg:#c9796a;color:#2a0806}.light .rows>div{border-color:#2a0806}.red{--bg:#120101}.sun{--bg:#1e0820}
.tl{display:flex;gap:14px}.tl i{height:88px;border-radius:10px}.acts{display:grid;grid-template-columns:repeat(7,1fr);gap:22px}.acts strong{font-size:68px;font-weight:900;font-stretch:110%;line-height:1}.acts small{font-size:32px}.acts b{display:block;font-size:33px;font-weight:800;margin:8px 0 4px}.acts span{display:block;font-size:28px;line-height:1.25;color:#d8d3ea}
.tags{display:grid;grid-template-columns:repeat(5,1fr);gap:22px}.tags>div{border-top:6px solid;background:#12101f;border-radius:0 0 14px 14px;padding:20px 22px 22px}.tags b{display:block;font-size:29px;line-height:1.15;min-height:68px}.tags s{display:block;font-size:30px;color:#b9b2d4;margin-top:10px}.tags strong{display:block;font-size:44px;font-weight:900;letter-spacing:-.02em;line-height:1.15}.tags em{display:block;font-style:normal;font-weight:800;font-size:33px;margin-top:6px}
.hl{font-size:41px;font-weight:800;line-height:1.2;border-top:4px solid ${Y};padding-top:24px}.hl small{display:block;font-size:26px;font-weight:400;margin-top:8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:64px}.jc{display:grid;grid-template-columns:repeat(3,1fr);gap:50px}.jc b{display:block;font-size:37px;font-weight:900;font-stretch:115%}.jc strong{display:block;font-size:35px;margin:8px 0 4px}.jc span{font-size:29px;color:#ddd8ee}
.score{display:flex;gap:100px}.score strong{display:block;white-space:nowrap;font-size:180px;font-weight:900;font-stretch:125%;line-height:.92;letter-spacing:-.04em}.score span{font-size:36px}
.six{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 26px}.six>div{display:grid;grid-template-columns:1fr auto;align-items:baseline}.six img{width:100%;height:232px;object-fit:cover;border-radius:12px;margin-bottom:12px}.six img,.six span,.six .sw{grid-column:1/-1}.six b{font-size:38px;font-weight:900;font-stretch:118%}.six em{font-style:normal;font-size:27px;color:${C}}.six span{font-size:29px;color:#d8d3ea;line-height:1.25}.six .sw{display:flex;gap:8px;margin-top:10px}.six .sw i{flex:1;height:26px;border-radius:6px;border:1px solid #ffffff33}
.bigc{background:${R};color:#12000b;border-radius:18px;padding:32px 36px}.bigc b{display:block;font-size:56px;font-weight:900;font-stretch:120%;line-height:1.05;margin-bottom:8px}.bigc span{font-size:35px}
/* manual */
.show{display:grid;place-items:center;border-radius:20px;overflow:hidden}.lg{display:grid;gap:20px}.lg .show{padding:34px 20px}.lg p{font-size:26px;margin-top:10px;color:#d8d3ea}
.sws{display:grid;grid-template-columns:repeat(5,1fr);gap:20px}.sws i{display:block;height:240px;border-radius:16px;border:2px solid #ffffff2a;margin-bottom:14px}.sws b{display:block;font-size:37px;font-weight:900;font-stretch:115%}.sws span{display:block;font-size:26px;line-height:1.4;color:#d8d3ea}
.prop{display:flex;height:64px;border-radius:12px;overflow:hidden;border:2px solid #ffffff2a}.states{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}.states>div{border:4px solid;border-radius:18px;padding:34px 26px}.states b{display:block;font-size:37px;font-weight:900;margin:22px 0 6px}.states span{font-size:29px;line-height:1.28;display:block}
.no{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.no .show{height:236px;background:#12101f}.no p{font-size:29px;margin-top:10px;line-height:1.2}
.apps{display:grid;grid-template-columns:repeat(4,1fr);gap:26px}.apps .show{height:520px}.apps p{font-size:29px;margin-top:12px}
.tv{background:#030308;border:10px solid #000;outline:3px solid #4b3f7c;border-radius:24px;position:relative;overflow:hidden}.tv>img{width:100%;height:100%;object-fit:cover;position:absolute}
.pie{white-space:nowrap}.flat .in:has(>:nth-child(2):last-child)>:last-child{margin:auto 0}`;
const H=`@page{size:1920px 1080px;margin:0}body{width:1920px}section{width:1920px;height:1080px}
.flat .in{inset:80px 96px 96px;justify-content:space-between}.ctit h1{font-size:134px;white-space:nowrap}
.scene .pic{position:absolute;inset:0}.scene .bg{width:100%;height:100%;left:var(--dx);top:0;object-position:50% 50%}.scene .sh{background:linear-gradient(90deg,var(--bg) 0,color-mix(in srgb,var(--bg) 90%,transparent) 34%,transparent 62%)}.scene.light .sh{background:none}
.scene .in{left:96px;width:45%;top:80px;bottom:96px;justify-content:center}.scene.light .in,.scene.red .in{width:39%}.scene.right .in{left:auto;right:96px}.scene.right .sh{transform:scaleX(-1)}
.scene.wide .in{width:auto;right:96px;top:64px;bottom:84px;justify-content:flex-start}.scene.wide .in>h1+*{margin-top:auto}.scene.wide .bg{top:-9%}.scene.wide .sh{background:linear-gradient(180deg,rgba(3,3,8,.93) 0,rgba(3,3,8,.4) 24%,transparent 38%,transparent 44%,#030308 66%)}`;
const V=`@page{size:1080px 1920px;margin:0}body{width:1080px;font-size:35px}section{width:1080px;height:1920px}
footer{left:72px;right:72px;bottom:44px;font-size:25px}h1{font-size:82px}h1.s{font-size:72px}.lead{font-size:40px}.note{font-size:28px}.in{gap:36px}
.ctop{left:64px;right:64px;font-size:30px}.ctit{left:64px;right:64px;bottom:90px}.ctit h1{font-size:150px;line-height:.92}.ctit p{font-size:48px;margin-top:30px}
.flat .in{inset:88px 72px 120px;justify-content:space-between}
.scene .pic{position:absolute;left:0;right:0;top:0;height:920px}.scene .bg{inset:0;width:100%;height:100%;object-position:var(--fx) 50%}.scene .sh{background:linear-gradient(0deg,var(--bg) 0,transparent 26%)}
.scene .in{left:72px;right:72px;bottom:130px;top:850px;justify-content:center}.scene.wide .pic{height:640px}.scene.wide .in{top:600px;justify-content:space-evenly}
.rows>div,.rows.w>div{grid-template-columns:250px 1fr;font-size:35px;padding:22px 0;gap:28px}
.cards.n3,.cards.n4{grid-template-columns:1fr}.cards.n2,.cards.k{grid-template-columns:1fr 1fr}.cards b{font-size:42px}.cards span{font-size:34px}
.tb .th{display:none}.tb>div{grid-template-columns:1fr 1fr;gap:6px 30px;padding:24px 0;font-size:35px}.tb span:first-child{grid-column:1/-1;font-size:39px}.tb span:not(:first-child)::before{content:attr(data-h);display:block;font-size:26px;color:#c4bedb;font-weight:400}
.steps{grid-template-columns:1fr;gap:0}.steps>div{display:grid;grid-template-columns:230px 1fr;column-gap:28px;border-top:3px solid ${C};padding:24px 0}.steps b{grid-row:span 2;font-size:44px}.steps strong{font-size:38px;margin:0 0 4px}.steps span{font-size:33px}
.ct{font-size:31px;gap:34px}.ct img{width:280px}.acts{grid-template-columns:1fr;gap:0}.acts>div{display:grid;grid-template-columns:200px 270px 1fr;gap:18px;align-items:baseline;border-top:2px solid #4a4175;padding:20px 0}.acts strong{font-size:58px}.acts b{margin:0;font-size:36px}.acts span{font-size:31px}
.tags{grid-template-columns:1fr;gap:16px}.tags>div{display:grid;grid-template-columns:1fr auto;gap:2px 20px;border-top:0;border-left:8px solid;border-radius:0 14px 14px 0;padding:18px 26px;align-items:baseline}.tags b{min-height:0;font-size:35px}.tags s{margin:0;font-size:32px;text-align:right}.tags strong{font-size:50px}.tags em{margin:0;font-size:37px;text-align:right}
.two,.jc{grid-template-columns:1fr;gap:38px}.jc b{font-size:44px}.jc strong{font-size:39px}.jc span{font-size:34px}.score{gap:60px}.score strong{font-size:170px}
.six{grid-template-columns:1fr 1fr;gap:34px 28px}.six>div{grid-template-columns:1fr}.six img{height:292px}.six b{font-size:42px}.six em{font-size:31px}.six span{font-size:32px}
.sws{grid-template-columns:1fr;gap:20px}.sws>div{display:grid;grid-template-columns:300px 1fr 1fr;column-gap:30px;align-items:center}.sws i{height:180px;grid-row:1;margin:0}.sws span{font-size:29px}.states{grid-template-columns:1fr 1fr}.no{grid-template-columns:1fr 1fr}.no .show{height:300px}.apps{grid-template-columns:1fr 1fr}.apps .show{height:600px}
.rows.w>div{grid-template-columns:295px 1fr}.tb.desc span:nth-child(2){grid-column:1/-1}.tb.desc span:nth-child(2)::before{display:none}.lg,.no{--lk:.7}.logo1{--lk:.76}.score strong{font-size:150px}.score{gap:50px}.trio{grid-template-columns:repeat(3,1fr)!important;gap:22px}.trio img{height:300px!important}.trio b{font-size:34px}.trio span{font-size:29px}.redes .show{height:560px}.redes b{font-size:37px!important}.six .sw{margin-top:4px}.offbox{bottom:170px!important}.hl{font-size:46px}.hl small{font-size:30px}`;
module.exports={C,R,Y,Z,N,W,iso,isoIn,seg,lockup,rows,cards,table,steps,lead,note,S,F,cover,contact,render,css,H,V};
