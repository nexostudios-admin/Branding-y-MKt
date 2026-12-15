// Renderiza zócalos (entrada, quieto, salida) y moscas en loop, cuadro a cuadro, con fondo transparente.
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,modo]=process.argv;const D=require('/home/user/Branding-y-MKt/propuestas/tercer-tiempo/consola/build.js');
const B='http://localhost:8777/consola/';
const enc=o=>Buffer.from(JSON.stringify(o)).toString('base64').replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const zInt=p=>({id:'int-'+p.id,tab:p.rol.toUpperCase(),izq:'ini:'+p.nombre.split(/\s+/).map(w=>w[0]).join('').slice(0,2).toUpperCase(),nombre:true,a:p.nombre,b:'{ig}@'+p.ig});
const items=[...D.integrantes.map(p=>[p.nombre.replace(/\s+/g,''),zInt(p)]),['Instagram_TercerTiempo',D.extra[0]],
 ...[['Sponsor_Tostado','sp-tostado'],['Sponsor_BirrasLeon','sp-birras'],['WhatsApp','wa'],['WhatsApp_QR','wa-qr'],['Suscribite','suscribite'],['Redes','redes'],['Despedida_Summer','desp-summer']].map(([n,id])=>[n,D.grupos.flatMap(g=>g.items).find(i=>i.id===id)])];
const FPS=25,DUR=8,SALE=7.3;
(async()=>{const b=await chromium.launch();const pg=await (await b.newContext({viewport:{width:1920,height:1080}})).newPage();
 const fijar=async t=>pg.evaluate(t=>{for(const a of document.getAnimations()){a.pause();const st=a._t0??(a._t0=(window.__T||0));a.currentTime=Math.max(0,(t-st)*1000)}},t);
 if(modo==='z'){for(const [nom,z0] of items){const z={...z0};delete z.card;const dir=`${OUT}/${nom}`;fs.mkdirSync(dir,{recursive:true});
   await pg.goto('about:blank');await pg.goto(B+'#aire?fondo=transparente&tema=summer&z='+enc(z));await pg.addStyleTag({content:'.t-summer .z .p::before{animation:none!important}'});await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
   await pg.evaluate(()=>{const e=document.getElementById('esc');ajustar(e);window.__T=0});
   let salio=false;
   for(let f=0;f<(process.env.SOLOPNG?0:FPS*DUR);f++){const t=f/FPS;
    if(!salio&&t>=SALE){salio=true;await pg.evaluate(t=>{document.getAnimations().forEach(a=>a._t0??=0);window.__T=t;document.querySelector('.z').classList.add('sale')},t)}
    await fijar(t);await pg.screenshot({path:`${dir}/f${String(f).padStart(4,'0')}.png`,omitBackground:true,clip:{x:0,y:740,width:1920,height:340}});}
   // placa fija (zócalo completo, quieto)
   await pg.goto('about:blank');await pg.goto(B+'#aire?fondo=transparente&tema=summer&z='+enc(z));await pg.evaluate(()=>document.fonts.ready);await pg.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));await pg.waitForTimeout(300);
   await pg.evaluate(()=>{ajustar(document.getElementById('esc'));document.getAnimations().forEach(a=>{a.pause();a.currentTime=(a.effect.getTiming().iterations===Infinity)?0:a.effect.getComputedTiming().endTime})});
   await pg.screenshot({path:`${OUT}/png_${nom}.png`,omitBackground:true});console.log('ok',nom)}}
 else{ // moscas: loop perfecto de 12 s
  const L=6;const CSS=`.mosca{animation:none!important}.mosca .m1{animation-duration:3s!important}.mosca .m2{animation-duration:6s!important;animation-delay:0s!important}.mosca img{animation-duration:3s!important}.mosca .br{animation-duration:6s!important}
  .mosca.nav .m2{animation-duration:3s!important}.mosca.nav img{animation-duration:1.5s!important}.mosca .chispa{animation-duration:2s!important}.mosca.fa img{animation-duration:1.5s!important}.mosca .fw{animation-duration:3s!important}
  .mosca.sum .m2{animation-duration:3s!important}.mosca .rayos{animation-duration:120s!important}.mosca.sum img{animation-duration:3s!important}`;
  for(const logo of ['summer','navidad','findeano']){const dir=`${OUT}/mosca_${logo}`;fs.mkdirSync(dir,{recursive:true});
   await pg.goto('about:blank');await pg.goto(B+`#aire?fondo=transparente&mosca=${logo}&pos=ad&tam=220`);await pg.addStyleTag({content:CSS});await pg.waitForTimeout(800);
   const anims=await pg.evaluate(()=>document.getAnimations().length);
   for(let f=0;f<L*FPS;f++){const t=f/FPS+L*10;await pg.evaluate(t=>{for(const a of document.getAnimations()){a.pause();const d=a.effect.getTiming().delay||0;a.currentTime=t*1000}},t);
    await pg.screenshot({path:`${dir}/f${String(f).padStart(4,'0')}.png`,omitBackground:true,clip:{x:1440,y:0,width:480,height:440}});}
   console.log('ok mosca',logo,anims)}}
 await b.close()})();
