// Exporta el laboratorio A/B/C a direccion/laboratorio/*.jpg y una lámina comparativa por pieza.
const path=require('path'),fs=require('fs');
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); }
const out=path.resolve(__dirname,'../direccion/laboratorio');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1500}});
await p.goto('file://'+path.join(__dirname,'laboratorio.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const ids=await p.$$eval('[data-id]',e=>e.map(x=>x.dataset.id));fs.mkdirSync(out,{recursive:true});
for(const id of ids){await (await p.$(`[data-id="${id}"]`)).screenshot({path:path.join(out,id+'.jpg'),type:'jpeg',quality:92});}
await b.close();console.log(ids.length)})();
