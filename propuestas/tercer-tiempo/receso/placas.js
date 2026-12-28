// Captura cada placa del receso como PNG 1920x1080. Uso: node placas.js <carpeta>
const {chromium}=require('playwright');const path=require('path');const out=process.argv[2]||__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+path.join(__dirname,'index.html'));const N=await p.evaluate(()=>window.NS);
for(let i=0;i<N;i++){await p.goto('file://'+path.join(__dirname,'index.html')+'?s='+i);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
 await p.screenshot({path:path.join(out,`p${String(i).padStart(2,'0')}.png`)})}console.log(N);await b.close()})();
