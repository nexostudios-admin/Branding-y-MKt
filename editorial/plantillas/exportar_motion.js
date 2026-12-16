// Renderiza los prototipos de motion cuadro a cuadro (30 fps) y arma MP4 H.264 con ffmpeg.
// Uso: node plantillas/exportar_motion.js
const path=require('path'),fs=require('fs'),{execFileSync}=require('child_process');
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); }
const REELS=[
  { id:'fab', dur:13, salida:'PROYECTO/FABBenok/DICIEMBRE/SEMANA_01/REELS/FABBENOK_2026-12-15_REEL_MOTION_PROTOTIPO.mp4' },
  { id:'ha',  dur:12, salida:'PROYECTO/HUELGA_AFECTIVA/DICIEMBRE/SEMANA_01/REELS/HUELGA_AFECTIVA_2026-12-15_REEL_01_MOTION.mp4' },
];
const FPS=30, raiz=path.resolve(__dirname,'..');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+path.join(__dirname,'motion.html'),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  for(const r of REELS){
    const tmp=fs.mkdtempSync('/tmp/claude-0/s/366261463222/scratchpad/frames-');
    await p.evaluate(id=>window.mostrar(id),r.id);
    const el=await p.$('#'+r.id);
    for(let f=0;f<r.dur*FPS;f++){
      await p.evaluate(t=>window.irA(t),f/FPS);
      await el.screenshot({path:path.join(tmp,String(f).padStart(5,'0')+'.jpg'),type:'jpeg',quality:95});
    }
    const out=path.join(raiz,r.salida); fs.mkdirSync(path.dirname(out),{recursive:true});
    execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',path.join(tmp,'%05d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','slow','-movflags','+faststart',out]);
    fs.rmSync(tmp,{recursive:true,force:true}); console.log(r.salida);
  }
  await b.close();
})();
