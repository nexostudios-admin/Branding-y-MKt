const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+__dirname+'/manual/index.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
await p.emulateMedia({media:'print'});
await p.evaluate(()=>{document.querySelectorAll('*').forEach(e=>{if(e.style&&e.style.zoom)e.style.zoom='';});document.body.style.zoom='';document.documentElement.style.zoom='';});
await p.pdf({path:__dirname+'/Sebastian_Molina_Manual_de_identidad.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();})();
