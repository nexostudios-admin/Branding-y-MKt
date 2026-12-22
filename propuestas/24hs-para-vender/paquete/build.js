// Uso: node build.js [pieza ...]   Genera los PDF en horizontal y vertical, y los logos.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');const s=require('./sistema');
const all=['manual','programa','sponsor','comercial','casting','token'],want=process.argv.slice(2).length?process.argv.slice(2):all;
const out=path.join(__dirname,'..','pdf');for(const d of['horizontal','vertical'])fs.mkdirSync(path.join(out,d),{recursive:true});
(async()=>{const b=await chromium.launch();
await Promise.all(want.map(async k=>{const d=require('./'+k);for(const [f,css,w,h] of[['horizontal',s.H,1920,1080],['vertical',s.V,1080,1920]]){
 const pages=d.pages.map((p,i)=>s.render(f=='vertical'&&p.cover&&p.img=='cover'?{...p,img:'cover_v'}:p,i,d.name)).join('\n');
 const file=path.join(__dirname,`${k}-${f}.html`);fs.writeFileSync(file,`<!doctype html><html lang="es"><meta charset="utf-8"><title>24 hs para vender: ${d.name}</title><style>${s.css}${css}</style><body>${pages}</body></html>`);
 const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+file);await p.evaluate(()=>document.fonts.ready);
 const bad=await p.evaluate(()=>[...document.querySelectorAll('section')].flatMap((e,i)=>{const q=e.getBoundingClientRect(),r=[];const n=e.querySelector('.in');if(n){const N=n.getBoundingClientRect(),k=[...n.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(x=>x.top)),bot=Math.max(...k.map(x=>x.bottom));if(top<N.top-2||bot>N.bottom+2)r.push(`alto ${Math.round(bot-top)}/${Math.round(N.height)}`)}
  for(const x of e.querySelectorAll('h1,p,b,span,strong,s,em')){const t=document.createRange();t.selectNodeContents(x);const g=t.getBoundingClientRect();if(g.width&&(g.right>q.right-20||g.left<q.left+20)){r.push('sale: '+x.textContent.slice(0,30));break}}return r.map(y=>`p${i+1} ${y}`)}));
 await p.pdf({path:path.join(out,f,`${d.file}_${f}.pdf`),width:w+'px',height:h+'px',printBackground:true,preferCSSPageSize:true});await p.close();fs.unlinkSync(file);console.log(k,f,d.pages.length,'pág.',bad.length?bad.join(' | '):'ok')}}));
await b.close()})();
