// node render.js [prueba | filtro por nombre, ej. "mosca"]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const out=path.join(__dirname,'..'),tmp=process.env.TMPF||'/tmp/cauvee',FPS=30;
(async()=>{const b=await chromium.launch();
const open=async(q,V)=>{const p=await b.newPage({viewport:V?{width:1080,height:1920}:{width:1920,height:1080}});await p.goto('file://'+__dirname+'/zocalo.html?'+q);await p.evaluate(()=>window.ready);return p};
const shot=(p,f)=>p.screenshot({path:f,omitBackground:true});
if(process.argv[2]=='prueba'){for(const[n,q,V]of[['a','v=nombre&m=1&bg=foto'],['b','v=tema&m=1&bg=light'],['c','v=cta&m=1&bg=foto&f=v',1],['d','v=tema&m=1&bg=light&f=v',1]]){const p=await open(q,V);await shot(p,`${tmp}/${n}.png`)}
const p=await open('v=nombre&bg=foto');await p.evaluate(()=>draw(.45));await shot(p,`${tmp}/e.png`);return b.close()}
const job=async(name,q,V,dur,vid,alpha=true)=>{if(process.argv[2]&&!new RegExp(process.argv[2]).test(name))return;const p=await open(q,V);await p.evaluate(()=>draw(3));if(alpha)await shot(p,`${out}/png/${name}.png`);if(!vid)return p.close();
const d=`${tmp}/${name}`;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});const zoc=!q.includes('ninguno'),m=q.includes('m=1');let hold;
for(let i=0;i<dur*FPS;i++){const t=i/FPS,f=`${d}/${String(i).padStart(4,'0')}.png`,still=(!zoc||(t>1.5&&t<dur-.85))&&(!m||t<4||t>6);
if(still&&hold){fs.linkSync(hold,f);continue}await p.evaluate(([t,x])=>draw(t,x),[t,dur]);await shot(p,f);hold=still?f:null}
await p.close();const a=['-y','-v','error','-framerate',FPS,'-i',`${d}/%04d.png`];
execFileSync('ffmpeg',[...a,...(alpha?['-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-alpha_bits','16','-qscale:v','12','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',`${out}/video/${name}.mov`]:['-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',`${out}/video/${name}.mp4`])].map(String));fs.rmSync(d,{recursive:true});console.log(name)};
const J=[];[0,1].forEach(V=>{const s=V?'vertical-9x16':'horizontal-16x9',f=V?'&f=v':'';
for(const n of['nombre','tema','cta'])J.push(()=>job(`zocalo-${n}_${s}`,`v=${n}${f}`,V,6,1));
J.push(()=>job(`mosca-blanca_${s}`,`v=ninguno&m=1${f}`,V,10,1));J.push(()=>job(`mosca-oscura_${s}`,`v=ninguno&m=1&tinta=1${f}`,V,10,1));
J.push(()=>job(`demo_${s}`,`v=nombre&m=1&bg=foto${f}`,V,8,1,false))});
await Promise.all([0,1,2,3].map(async()=>{while(J.length)await J.shift()()}));
await b.close()})();
