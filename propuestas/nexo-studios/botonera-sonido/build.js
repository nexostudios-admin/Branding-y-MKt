// Arma index.html de la botonera de sonido cifrando la aplicación con el usuario y la clave del operador.
// Uso: BOT_USER=... BOT_PASS=... node build.js   (la clave no se guarda en el repo)
// app.html es la fuente: todo lo que está entre <!--APP--> y <!--/APP--> se cifra.
const fs = require('fs'), path = require('path'), { webcrypto: c } = require('crypto');
const AQUI = __dirname;
(async () => {
  const u = process.env.BOT_USER, p = process.env.BOT_PASS;
  if (!u || !p) { console.error('Faltan BOT_USER / BOT_PASS'); process.exit(1); }
  const src = fs.readFileSync(path.join(AQUI, 'app.html'), 'utf8');
  const m = src.match(/<!--APP-->([\s\S]*?)<script>([\s\S]*?)<\/script>\s*<!--\/APP-->/);
  if (!m) throw new Error('No encuentro el bloque <!--APP--> en app.html');
  const payload = JSON.stringify({ html: m[1], js: m[2] });
  const salt = c.getRandomValues(new Uint8Array(16)), iv = c.getRandomValues(new Uint8Array(12));
  const base = await c.subtle.importKey('raw', new TextEncoder().encode(u.trim().toLowerCase() + ':' + p), 'PBKDF2', false, ['deriveBits']);
  const raw = new Uint8Array(await c.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: 200000 }, base, 256));
  const k = await c.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, k, new TextEncoder().encode(payload)));
  const CIF = Buffer.concat([salt, iv, ct]).toString('base64');
  const login = `<div class="login" id="login"><form id="lf"><img src="img/nexo-studios.png" alt="Nexo Studios"><b>Botonera de sonido</b>
  <input id="lu" placeholder="Usuario" autocomplete="username" autocapitalize="off"><input id="lp" type="password" placeholder="Contraseña" autocomplete="current-password">
  <button class="btn bajar" id="lgo">Entrar</button><span id="lerr"></span></form></div>
<div id="app"></div>
<script>
'use strict';
const CIF='${CIF}',LLAVE='nexo-bot-llave';
const b64=s=>Uint8Array.from(atob(s),ch=>ch.charCodeAt(0));
const bin=b64(CIF),SALT=bin.slice(0,16),IV=bin.slice(16,28),CT=bin.slice(28);
async function abrir(raw){const k=await crypto.subtle.importKey('raw',raw,'AES-GCM',false,['decrypt']);return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:IV},k,CT)))}
function arrancar(app){document.getElementById('login').remove();document.getElementById('app').outerHTML=app.html;const s=document.createElement('script');s.textContent=app.js;document.body.appendChild(s)}
(async()=>{let r=null;try{r=localStorage.getItem(LLAVE)}catch(_){}
  if(r){try{arrancar(await abrir(b64(r)));return}catch(_){try{localStorage.removeItem(LLAVE)}catch(__){}}}
  document.getElementById('login').classList.add('on');document.getElementById('lu').focus()})();
document.getElementById('lf').onsubmit=async ev=>{ev.preventDefault();const u=document.getElementById('lu').value.trim().toLowerCase(),p=document.getElementById('lp').value;
  document.getElementById('lerr').textContent='Verificando…';
  try{const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(u+':'+p),'PBKDF2',false,['deriveBits']);
    const raw=new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:SALT,iterations:200000},base,256));
    const app=await abrir(raw);try{localStorage.setItem(LLAVE,btoa(String.fromCharCode(...raw)))}catch(_){}arrancar(app)}
  catch(_){document.getElementById('lerr').textContent='Usuario o contraseña incorrectos'}};
</script>`;
  const css = `.login{position:fixed;inset:0;display:none;align-items:center;justify-content:center;z-index:20;background:radial-gradient(60% 50% at 50% 0%,rgba(30,123,255,.25),transparent 70%),var(--bg)}
.login.on{display:flex}.login form{display:grid;gap:12px;width:min(340px,90vw);justify-items:stretch;text-align:center}
.login img{height:84px;justify-self:center;filter:drop-shadow(0 4px 14px rgba(30,123,255,.4))}.login b{font:400 20px/1.2 'Russo One',sans-serif;letter-spacing:.04em;text-transform:uppercase;margin-bottom:6px}
.login input{background:#0a0f20;border:1px solid var(--linea);border-radius:12px;padding:12px 14px;font-size:15px}.login #lerr{min-height:18px;color:#ff8a93;font-size:13px}
</style>`;
  const out = src.replace(m[0], login).replace('</style>', css);
  fs.writeFileSync(path.join(AQUI, 'index.html'), out);
  console.log('ok index.html', out.length);
})();
