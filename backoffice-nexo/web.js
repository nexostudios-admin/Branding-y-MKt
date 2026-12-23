// Conexión de la web con su servidor (api/oficina.mjs). Imita la base del artifact para que app.js sea el mismo.
window.NEXO_WEB=(function(){
"use strict";
const subs=[];let cache=null,rev="",timer=null,onExpire=()=>{};
// Las lecturas y el ingreso se reintentan una vez si la red o el servidor no contestan. Guardar no: podría duplicar.
async function send(accion,body){
  const again=!body||accion==="login";
  for(let i=0;;i++){
    let r=null;try{r=await request(accion,body,again?10000:30000)}catch(e){}
    if(r&&r.status<502)return r;
    if(!again||i){if(r)return r;throw{code:"unavailable",message:"No se pudo conectar. Probá de nuevo."}}
    await new Promise(ok=>setTimeout(ok,600));
  }
}
const request=(accion,body,ms)=>fetch("/oficina/api/"+accion,{signal:AbortSignal.timeout?AbortSignal.timeout(ms):undefined,method:body?"POST":"GET",credentials:"same-origin",headers:body?{"content-type":"application/json","x-oficina":"1"}:{"x-oficina":"1"},body:body?JSON.stringify(body):undefined});
async function call(accion,body){
  const r=await send(accion,body);
  if(r.status===204)return null;
  const d=await r.json().catch(()=>({}));
  if(r.status===401&&accion!=="login"&&accion!=="sesion"){stop();onExpire()}
  if(!r.ok)throw{code:r.status===403?"permission_denied":"unavailable",message:d.error||"No se pudo conectar. Probá de nuevo."};
  return d;
}
const emit=f=>{if(cache)f(cache)};
let running=null;
function refresh(){return running||(running=(async()=>{try{const d=await call("datos?rev="+encodeURIComponent(rev));if(d){cache=d;rev=d.rev;subs.forEach(emit)}}finally{running=null}})())}
async function after(p){const r=await p;if(running)await running.catch(()=>{});await refresh().catch(()=>{});return r}
function start(){stop();const loop=async()=>{if(!document.hidden)try{await refresh()}catch(e){}timer=setTimeout(loop,cache?12000:3000)};loop()}
function stop(){clearTimeout(timer);timer=null}
document.addEventListener("visibilitychange",()=>{if(!document.hidden&&timer)refresh().catch(()=>{})});
const doc=(col,id)=>({id,
  set:data=>after(call("guardar",{op:"set",col,id,data})),
  update:data=>after(call("guardar",{op:"update",col,id,data})),
  delete:()=>after(call("guardar",{op:"delete",col,id})),
  onSnapshot:f=>{const g=c=>{const x=(c.data[col]||[]).find(d=>d.id===id);f({exists:!!x,data:()=>x})};subs.push(g);emit(g)}});
const collection=col=>({
  doc:id=>doc(col,id||crypto.randomUUID()),
  add:data=>doc(col,crypto.randomUUID()).set(data),
  onSnapshot:f=>{const g=c=>f({docs:(c.data[col]||[]).map(d=>({id:d.id,data:()=>d}))});subs.push(g);emit(g)}});
return{
  db:{collection,doc:p=>{const [c,i]=p.split("/");return doc(c,i)}},
  start,onExpire:f=>{onExpire=f},
  session:async()=>{const d=await call("sesion");return d&&d.me},
  login:async(usuario,clave)=>(await call("login",{usuario,clave})).me,
  logout:()=>call("salir",{}),
  history:()=>call("historial"),
  saveUser:d=>after(call("usuario",d)),
};
})();
