// Marcos 1920x1080 con hueco transparente para la pantalla del celular (PNG con alfa para vMix). Uso: node render.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [c,n] of [['boca','Boca'],['river','River'],['gen','General']]){
 await p.goto('file://'+path.join(__dirname,'index.html')+'?c='+c);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:path.join(__dirname,`Marco_SorteoCelular_${n}_1920x1080.png`),omitBackground:true})}
await b.close()})();
