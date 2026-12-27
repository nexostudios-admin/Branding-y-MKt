// Miniatura de YouTube 1280x720 del vivo del 27/12. Uso: node render.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:path.join(__dirname,'Miniatura_YouTube_TercerTiempo_27-12_1280x720.png')});await b.close()})();
