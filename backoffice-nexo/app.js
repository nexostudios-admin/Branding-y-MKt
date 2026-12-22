(function(){
"use strict";
const IMG=/*LOGOS*/{};
const WEB=window.NEXO_WEB||null; // presente solo en la web propia (web.js)

// ---------- perfiles ----------
// direccion: ve y edita todo (colección "team", solo legible por Editores del artifact)
// lectura:   solo programas al aire y en proyección (colección "guests")
// Los permisos reales están en las reglas de la base: ver README.
const MOD={home:"Inicio",events:"Agenda",programs:"Programas",shifts:"Jornadas y horas",budgets:"Presupuestos",projects:"Clientes",expenses:"Gastos",sponsors:"Sponsors",ads:"Pautas",staff:"Personal",equipment:"Equipamiento"};
const BOTTOM=["home","events","programs","shifts"];
const SHORT={shifts:"Jornadas"};
const ICON={home:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',events:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',programs:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M8 2l4 4 4-4"/>',shifts:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',more:'<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>'};
const svg=k=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[k]}</svg>`;

// ---------- catálogos ----------
const DAYS=["Domingo","Lunes","Martes","Miércoles","Jueves","Viernes","Sábado"];
const MONTHS=["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"];
const EV_TYPES={programa:"Programa",alquiler:"Alquiler / cliente",grabacion:"Grabación / proyecto",reunion:"Reunión",otro:"Otro"};
const EV_COLOR={programa:"#8F0000",alquiler:"#0050F0",grabacion:"#0B7A43",reunion:"#4A5687",otro:"#8A6A2E"};
const P_ST=["Al aire","En proyección","En pausa","Archivado"],P_VIS=["Al aire","En proyección"];
const STAGES=["Dirección General","Producción General","Operación Técnica","Grabado","Cerrado"];
const CHECK=[["opening","El opening"],["cancion","La canción de apertura"],["guion","El guion técnico"],["integrantes","Los integrantes"],["visuales","Visuales y diseño del proyecto"]];
const BUDGET_ST=["Sin presupuesto","Borrador","Para aprobar","Aprobado","Enviado al cliente","Seña cobrada","Pagado"];
const VERT=["Nexo Studios","Nexo Produce","Nexo Social Media"];
const AREAS=["Dirección General","Producción General","Finanzas","Marketing y comunicación","Operaciones","Sonido","Social Media","Técnica"];
const RATE=["Por hora","Por jornada","Sin cargo"];

const SCHEMAS={
  programs:{one:"programa",fields:[
    {k:"name",l:"Nombre",t:"text",req:1,full:1},
    {k:"status",l:"Estado",t:"select",o:P_ST},
    {k:"model",l:"Modalidad",t:"select",o:["Directo Nexo","Coproducción","Cliente"],blank:1},
    {k:"day",l:"Día de emisión",t:"select",o:["1","2","3","4","5","6","0"],ol:DAYS,blank:1},
    {k:"launch",l:"Lanzamiento",t:"text",ph:"Ej.: marzo 2027"},
    {k:"start",l:"Desde",t:"time"},{k:"end",l:"Hasta",t:"time"},
    {k:"from",l:"Primera emisión",t:"date"},{k:"platform",l:"Dónde sale",t:"text"},
    {k:"format",l:"De qué se trata",t:"textarea",full:1},
    {k:"crew",l:"Equipo asignado",t:"crew",full:1},
    {k:"logo",l:"Logo",t:"logo",full:1},
    {k:"bg",l:"Color de fondo",t:"color"},{k:"accent",l:"Color de acento",t:"color"},
    {k:"notes",l:"Notas internas (solo dirección)",t:"textarea",full:1}]},
  events:{one:"evento",fields:[
    {k:"title",l:"Qué es",t:"text",req:1,full:1},
    {k:"type",l:"Tipo",t:"select",o:Object.keys(EV_TYPES),ol:EV_TYPES},
    {k:"program",l:"Programa",t:"program"},
    {k:"date",l:"Fecha",t:"date",req:1},
    {k:"repeat",l:"Se repite",t:"select",o:["no","semanal"],ol:{no:"No",semanal:"Todas las semanas"}},
    {k:"start",l:"Desde",t:"time",req:1},{k:"end",l:"Hasta",t:"time",req:1},
    {k:"until",l:"Repite hasta",t:"date"},{k:"who",l:"Responsable",t:"text"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  shifts:{one:"jornada",fields:[
    {k:"person",l:"Persona",t:"person",req:1},
    {k:"date",l:"Fecha",t:"date",req:1},
    {k:"program",l:"Programa",t:"program"},
    {k:"task",l:"Tarea",t:"text",ph:"Ej.: cámaras, sonido"},
    {k:"start",l:"Entró",t:"time",req:1},{k:"end",l:"Salió",t:"time",req:1},
    {k:"rateType",l:"Se paga",t:"select",o:RATE},
    {k:"rate",l:"Valor ($)",t:"number"},
    {k:"_calc",t:"calc"},
    {k:"status",l:"Pago",t:"select",o:["Pendiente","Pagada"]},
    {k:"paidAt",l:"Fecha de pago",t:"date"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  budgets:{one:"partida",fields:[
    {k:"concept",l:"Concepto",t:"text",req:1,full:1},
    {k:"program",l:"Programa",t:"program",req:1},
    {k:"kind",l:"Tipo",t:"select",o:["Costo","Ingreso"]},
    {k:"month",l:"Mes",t:"month",req:1},
    {k:"repeat",l:"Se repite",t:"select",o:["no","mensual"],ol:{no:"Solo ese mes",mensual:"Todos los meses desde ahí"}},
    {k:"amount",l:"Monto ($)",t:"number",req:1},
    {k:"status",l:"Estado",t:"select",o:["Estimado","Para aprobar","Aprobado"]},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  projects:{one:"proyecto",fields:[
    {k:"title",l:"Proyecto",t:"text",req:1,full:1},
    {k:"client",l:"Cliente",t:"text"},
    {k:"vertical",l:"Servicio",t:"select",o:VERT},
    {k:"kind",l:"Tipo",t:"select",o:["Podcast","Live set","Streaming","Programa propio","Redes sociales","Alquiler de estudio","Otro"]},
    {k:"stage",l:"Etapa",t:"select",o:STAGES},
    {k:"date",l:"Día de grabación",t:"date",full:1},
    {k:"start",l:"Desde",t:"time"},{k:"end",l:"Hasta",t:"time"},
    {k:"hours",l:"Horas de estudio",t:"number"},
    {k:"mode",l:"Hora",t:"select",o:["tecnica","completa"],ol:{tecnica:"Técnica",completa:"Completa (con producción)"}},
    {k:"extras",l:"Abono o adicionales ($)",t:"number"},{k:"extrasNote",l:"Qué incluye",t:"text"},
    {k:"_budget",t:"budget"},
    {k:"budgetStatus",l:"Presupuesto",t:"select",o:BUDGET_ST,full:1},
    {k:"checklist",l:"Lo que técnica tiene que recibir",t:"checks",o:CHECK,full:1},
    {k:"drive",l:"Link al drive",t:"text",full:1},
    {k:"owner",l:"Responsable",t:"text"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  expenses:{one:"gasto",fields:[
    {k:"concept",l:"Concepto",t:"text",req:1,full:1},
    {k:"date",l:"Fecha",t:"date",req:1},{k:"program",l:"Programa",t:"program"},
    {k:"category",l:"Categoría",t:"select",o:["Equipamiento","Obra y set","Servicios","Alquiler del local","Honorarios","Pautas","Producción de programas","Impuestos y contador","Otros"],full:1},
    {k:"amount",l:"Monto",t:"number",req:1},{k:"currency",l:"Moneda",t:"select",o:["ARS","USD"]},
    {k:"status",l:"Estado",t:"select",o:["Pendiente","Pagado"]},{k:"paidBy",l:"Pagó / paga",t:"text"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  sponsors:{one:"sponsor",fields:[
    {k:"brand",l:"Marca",t:"text",req:1,full:1},
    {k:"sector",l:"Rubro",t:"text"},{k:"program",l:"Programa",t:"program"},
    {k:"level",l:"Nivel o forma de entrar",t:"text"},
    {k:"status",l:"Estado",t:"select",o:["Primer contacto","En charla","Propuesta enviada","Cerrado","Perdido"]},
    {k:"value",l:"Valor",t:"number"},{k:"currency",l:"Moneda",t:"select",o:["ARS","USD","Canje"]},
    {k:"next",l:"Próximo paso",t:"text",full:1},
    {k:"owner",l:"Responsable",t:"text"},{k:"date",l:"Último contacto",t:"date"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  ads:{one:"pauta",fields:[
    {k:"name",l:"Campaña",t:"text",req:1,full:1},
    {k:"platform",l:"Plataforma",t:"select",o:["Meta (Instagram/Facebook)","TikTok","Google","YouTube","Influencer / canje","Otra"]},
    {k:"target",l:"Qué promociona",t:"text"},
    {k:"start",l:"Desde",t:"date"},{k:"end",l:"Hasta",t:"date"},
    {k:"budget",l:"Presupuesto",t:"number"},{k:"currency",l:"Moneda",t:"select",o:["ARS","USD"]},
    {k:"status",l:"Estado",t:"select",o:["Planificada","Activa","Pausada","Terminada"]},{k:"owner",l:"Responsable",t:"text"},
    {k:"results",l:"Resultados",t:"textarea",full:1}]},
  staff:{one:"persona",fields:[
    {k:"name",l:"Nombre",t:"text",req:1,full:1},
    {k:"role",l:"Rol",t:"text",full:1},
    {k:"area",l:"Área",t:"select",o:AREAS,blank:1},
    {k:"kind",l:"Vínculo",t:"select",o:["Socio","Inversor","Equipo fijo","Freelance","Invitado"]},
    {k:"rateType",l:"Cómo cobra",t:"select",o:RATE,blank:1},{k:"rate",l:"Valor ($)",t:"number"},
    {k:"contact",l:"Contacto",t:"text"},{k:"availability",l:"Disponibilidad",t:"text"},
    {k:"conditions",l:"Condiciones",t:"text",full:1},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  equipment:{one:"equipo",fields:[
    {k:"name",l:"Equipo",t:"text",req:1,full:1},
    {k:"category",l:"Categoría",t:"select",o:["Audio","Video","Iluminación","Control y emisión","Monitoreo","Infraestructura","Set"]},
    {k:"qty",l:"Cantidad",t:"number"},
    {k:"status",l:"Estado",t:"select",o:["Sin revisar","Operativo","En reparación","Prestado","Falta"]},
    {k:"sector",l:"Sector",t:"select",o:["Conducción","Entrevistas","Live set","Control","Depósito","Todo el piso"],blank:1},
    {k:"valueUSD",l:"Valor (USD)",t:"number"},{k:"owner",l:"De quién es",t:"text"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]}
};
const DEFAULTS={events:()=>({type:"alquiler",repeat:"no",date:iso(new Date()),start:"18:00",end:"20:00"}),shifts:()=>({date:iso(new Date()),start:"18:00",end:"20:00",rateType:"Por hora",status:"Pendiente"}),budgets:()=>({kind:"Costo",month:S.month,repeat:"no",status:"Estimado"}),projects:()=>({vertical:"Nexo Studios",kind:"Podcast",stage:"Dirección General",mode:"tecnica",hours:2,budgetStatus:"Sin presupuesto",checklist:{}}),sponsors:()=>({status:"Primer contacto",currency:"ARS",date:iso(new Date())}),ads:()=>({currency:"ARS",status:"Planificada"}),expenses:()=>({date:iso(new Date()),currency:"ARS",status:"Pendiente"}),programs:()=>({status:"En proyección",bg:"#001A70",accent:"#F01010",crew:[]}),equipment:()=>({status:"Sin revisar",qty:1}),staff:()=>({kind:"Freelance"})};
// programs_off guarda los programas en pausa o archivados, y programs_notes las notas internas: solo dirección los lee
const ADMIN_COLS=["programs_off","programs_notes","events","shifts","budgets","projects","sponsors","ads","expenses","equipment","staff"];

// ---------- estado ----------
const S={db:null,user:null,dbState:"loading",data:{},loaded:{},canEdit:null,rates:null,me:null,tab:"home",filter:{},q:"",week:mondayOf(new Date()),month:iso(new Date()).slice(0,7),seg:"programas",form:null,restore:null};
["programs","guests","team",...ADMIN_COLS].forEach(c=>S.data[c]=[]);
const $=id=>document.getElementById(id);

// ---------- utilidades ----------
function esc(v){return String(v==null?"":v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function pad(n){return String(n).padStart(2,"0")}
function iso(d){return d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate())}
function parse(s){const [y,m,d]=String(s).split("-").map(Number);return new Date(y,(m||1)-1,d||1)}
function mondayOf(d){const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());x.setDate(x.getDate()-((x.getDay()+6)%7));return x}
function addDays(d,n){const x=new Date(d);x.setDate(x.getDate()+n);return x}
function nice(s){if(!s)return"";const d=parse(s);return d.getDate()+" de "+MONTHS[d.getMonth()]}
function monthName(ym){const [y,m]=ym.split("-").map(Number);return MONTHS[m-1]+" "+y}
function shiftMonth(ym,n){const [y,m]=ym.split("-").map(Number);return iso(new Date(y,m-1+n,1)).slice(0,7)}
function money(n,c){if(c==="Canje")return"Canje";if(n===""||n==null||isNaN(n))return"";return(n<0?"-":"")+(c==="USD"?"USD ":"$ ")+Math.abs(n).toLocaleString("es-AR",{maximumFractionDigits:0})}
function mins(t){if(!t)return 0;const [h,m]=t.split(":").map(Number);return h*60+(m||0)}
function endMins(e){if(!e.end)return mins(e.start)+60;const m=mins(e.end);return m<=mins(e.start)?m+1440:m}
function hrs(n){return Number(n.toFixed(2)).toLocaleString("es-AR")+" h"}
function span(e){return e.start?e.start+(e.end?" a "+e.end:""):""}
function initials(n){return String(n||"?").split(/\s+/).slice(0,2).map(w=>w[0]).join("").toUpperCase()}
function norm(s){return String(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim()}
function sum(a,f){return a.reduce((t,x)=>t+Number(f(x)||0),0)}
function toast(m){const t=$("toast");t.textContent=m;t.classList.add("show");clearTimeout(toast._t);toast._t=setTimeout(()=>t.classList.remove("show"),2600)}
function stClass(s){return({"Pagado":"st-ok","Pagada":"st-ok","Operativo":"st-ok","Activa":"st-ok","Al aire":"st-ok","Aprobado":"st-ok","Seña cobrada":"st-ok","Cerrado":"st-ok","En proyección":"st-info","Pendiente":"st-warn","En reparación":"st-warn","Pausada":"st-warn","Prestado":"st-warn","Para aprobar":"st-warn","En pausa":"st-warn","Propuesta enviada":"st-warn","Falta":"st-bad","Perdido":"st-bad"})[s]||"st-mute"}
const boss=()=>!!S.me&&S.me.profile==="direccion";
function rates(){return Object.assign({hourTech:0,hourFull:0,minHours:2,deposit:50,validity:15},S.rates||{})}
function budget(p){const r=rates(),q=Number(p.hours||0),h=q?Math.max(r.minHours,q):0,rate=p.mode==="completa"?r.hourFull:r.hourTech,base=h*rate,ex=Number(p.extras||0),total=base+ex;return{h,rate,base,ex,total,dep:Math.round(total*r.deposit/100),r}}
function checkCount(p){const c=p.checklist||{};return CHECK.filter(([k])=>c[k]).length}
function shiftCalc(s){const h=s.start&&s.end?(endMins(s)-mins(s.start))/60:0,r=Number(s.rate||0);return{h,amount:s.rateType==="Por hora"?Math.round(h*r):s.rateType==="Por jornada"?r:0}}

// ---------- programas ----------
const allPrograms=()=>[...S.data.programs,...S.data.programs_off].sort((a,b)=>(a.order||99)-(b.order||99)||String(a.name).localeCompare(b.name));
const program=id=>S.data.programs.find(p=>p.id===id)||S.data.programs_off.find(p=>p.id===id);
const pName=id=>{const p=id&&program(id);return p?p.name:""};
const staffName=id=>{const p=S.data.staff.find(x=>x.id===id);return p?p.name:""};
const hex6=(v,d)=>/^#[0-9a-f]{6}$/i.test(v||"")?v:d;
function ink(bg){const n=parseInt(bg.slice(1),16);return(0.299*(n>>16)+0.587*((n>>8)&255)+0.114*(n&255))>150?"#0F1626":"#FFFFFF"}
function brand(p){const b=hex6(p.bg,"#001A70");return`--pb:${b};--pi:${ink(b)};--pa:${hex6(p.accent,"#F01010")}`}
function logoSrc(p){if(/^data:image\/(webp|png|jpeg);base64,[A-Za-z0-9+/=]+$/.test(p.logo||""))return p.logo;return Object.prototype.hasOwnProperty.call(IMG,p.logoKey)?IMG[p.logoKey]:""}
function mark(p){const s=logoSrc(p);return`<div class="mark">${s?`<img src="${s}" alt="${esc(p.name)}">`:`<div class="word">${esc(p.name)}</div>`}</div>`}
function when(p){const d=p.day!==""&&p.day!=null?DAYS[p.day]:"";if(!d)return p.launch?"Desde "+p.launch:"Día a confirmar";return d+(p.start?" "+span(p):", horario a confirmar")}

function eventsOn(day){
  const key=iso(day),wd=day.getDay();
  const prog=S.data.programs.filter(p=>p.status==="Al aire"&&p.day!==""&&p.day!=null&&Number(p.day)===wd&&(!p.from||key>=p.from)).map(p=>({_c:"air",id:p.id,title:p.name,type:"programa",start:p.start||"",end:p.end||"",off:(p.skip||[]).includes(key),key}));
  const ev=S.data.events.filter(e=>{if(!e.date)return false;if(e.repeat==="semanal"){if(e.date>key||(e.until&&key>e.until))return false;return parse(e.date).getDay()===wd}return e.date===key}).map(e=>Object.assign({},e,{_c:"events"}));
  const pr=S.data.projects.filter(p=>p.date===key&&p.start).map(p=>({_c:"projects",id:p.id,title:(p.title||"Proyecto")+(p.client?" · "+p.client:""),type:"grabacion",start:p.start,end:p.end||"",who:p.owner}));
  const all=prog.concat(ev,pr).sort((a,b)=>(a.start?mins(a.start):9999)-(b.start?mins(b.start):9999));
  const act=all.filter(e=>e.start&&!e.off&&e.type!=="reunion");
  act.forEach((e,i)=>{if(act.some((o,j)=>i!==j&&mins(o.start)<endMins(e)&&mins(e.start)<endMins(o)))e.clash=1});
  return all;
}
const evColor=e=>e._c==="air"?hex6((program(e.id)||{}).accent,EV_COLOR.programa):EV_COLOR[e.type]||"#4A5687";

// ---------- contraseñas ----------
function hex(buf){return Array.from(new Uint8Array(buf)).map(b=>b.toString(16).padStart(2,"0")).join("")}
async function hashPass(pass,salt){const enc=new TextEncoder(),key=await crypto.subtle.importKey("raw",enc.encode(pass),"PBKDF2",false,["deriveBits"]);return hex(await crypto.subtle.deriveBits({name:"PBKDF2",salt:enc.encode(salt),iterations:150000,hash:"SHA-256"},key,256))}
function newSalt(){const a=new Uint8Array(16);crypto.getRandomValues(a);return hex(a)}
const SKEY="nexo-bo-session";
function saveSession(id){try{localStorage.setItem(SKEY,JSON.stringify({id,exp:Date.now()+7*864e5}))}catch(e){}}
function readSession(){try{const s=JSON.parse(localStorage.getItem(SKEY)||"null");if(s&&s.exp>Date.now())return s.id}catch(e){}return null}
function clearSession(){try{localStorage.removeItem(SKEY)}catch(e){}}
try{const t=localStorage.getItem("nexo-bo-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}
function toggleTheme(){const cur=document.documentElement.getAttribute("data-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"),nx=cur==="dark"?"light":"dark";document.documentElement.setAttribute("data-theme",nx);try{localStorage.setItem("nexo-bo-theme",nx)}catch(e){}}
const users=()=>[...S.data.team.map(u=>Object.assign({},u,{profile:"direccion",_c:"team"})),...S.data.guests.map(u=>Object.assign({},u,{profile:"lectura",_c:"guests"}))];

// ---------- render ----------
function render(){
  const root=$("root");
  if(!S.me){if(root.querySelector("#passForm")&&S.dbState==="ready")return;root.innerHTML=viewLogin();bindLogin(root);return}
  if(!boss())S.tab="programs";
  const tabs=boss()?Object.keys(MOD):[];
  root.innerHTML=`<header class="top"><div class="bar"><img class="logo" src="${IMG.nexo}" alt="NEXO Studios"><div class="grow"></div>
    <button class="me" id="meBtn" aria-label="Mi cuenta"><span class="avatar">${esc(initials(S.me.name))}</span><span>${esc(S.me.name.split(" ")[0])}</span></button></div>
    ${tabs.length?`<nav class="navtop" aria-label="Secciones">${tabs.map(m=>`<button data-tab="${m}" ${S.tab===m?'aria-current="page"':""}>${MOD[m]}</button>`).join("")}</nav>`:""}</header>
  <main>${viewTab()}</main>
  ${tabs.length?`<nav class="bottom" aria-label="Secciones">${BOTTOM.map(m=>`<button data-tab="${m}" ${S.tab===m?'aria-current="page"':""}>${svg(m)}${SHORT[m]||MOD[m]}</button>`).join("")}<button id="moreBtn" ${!BOTTOM.includes(S.tab)?'aria-current="page"':""}>${svg("more")}Más</button></nav>`:""}`;
  bindApp(root);
}
function viewTab(){
  if(boss()&&S.canEdit===false)return `<div class="notice warn">Tu usuario es de dirección, pero la cuenta de Claude con la que abriste el link no tiene permiso de edición. Pedile a quien publicó el back office que te comparta el link como <b>Editor</b>.</div>`;
  if(boss()&&!ADMIN_COLS.every(c=>S.loaded[c]))return `<p class="ro">Cargando…</p>`;
  switch(S.tab){case"home":return viewHome();case"events":return viewCalendar();case"programs":return viewPrograms();case"shifts":return viewShifts();case"budgets":return viewBudgets();default:return viewList(S.tab)}
}

// ---------- login ----------
function viewLogin(){
  const body=S.dbState==="loading"?`<p class="lead">Cargando…</p>`:S.dbState==="none"?`<p class="lead">Para entrar, abrí este link desde claude.ai con la cuenta a la que te lo compartieron.</p>`:
  `<p class="lead">Ingresá con tu nombre completo.</p><form class="pass" id="passForm" novalidate>
    <label for="u1">Usuario<input type="text" id="u1" name="username" autocomplete="username" autocapitalize="words" placeholder="Nombre y apellido"></label>
    <label for="p1">Contraseña<input type="password" id="p1" autocomplete="current-password"></label>
    <div class="err" role="alert"></div><button class="btn" type="submit" id="goBtn">Entrar</button></form>`;
  return `<div class="login"><img class="logo" src="${IMG.nexo}" alt="NEXO Studios"><h1>Back office</h1>${body}<div class="fine">Uso interno del equipo de NEXO Studios</div></div>`;
}
function bindLogin(root){
  const f=root.querySelector("#passForm");if(!f)return;
  f.onsubmit=async e=>{
    e.preventDefault();
    const err=root.querySelector(".err"),go=$("goBtn"),u=norm($("u1").value),p=$("p1").value;err.textContent="";
    if(!u||!p){err.textContent="Completá usuario y contraseña.";return}
    go.disabled=true;
    if(WEB){try{login(await WEB.login($("u1").value,p));WEB.start()}catch(x){err.textContent=x.message||"No se pudo conectar. Probá de nuevo.";go.disabled=false}return}
    try{
      const m=users().find(x=>norm(x.name)===u||(x.alias||[]).some(a=>norm(a)===u));
      if(!m||!m.passHash||await hashPass(p,m.salt||"")!==m.passHash){err.textContent=!m&&S.canEdit===false?"No encontramos ese usuario. Si sos de dirección, pedí que te compartan el link como Editor.":"Usuario o contraseña incorrectos.";go.disabled=false;return}
      login(m);
    }catch(x){err.textContent="No se pudo ingresar. Probá de nuevo.";go.disabled=false}
  };
}
function login(m){S.me=m;if(!WEB)saveSession(m._c+"/"+m.id);S.tab=boss()?"home":"programs";if(boss())subscribeAdmin();render();window.scrollTo(0,0)}
function logout(){if(WEB){WEB.logout().then(()=>location.reload(),()=>toast("No se pudo cerrar la sesión. Probá de nuevo."));return}clearSession();$("dlg").close();S.me=null;$("root").innerHTML="";render()}

// ---------- inicio ----------
function piso(){
  const now=new Date(),evs=eventsOn(now).filter(e=>!e.off),timed=evs.filter(e=>e.start),H0=8,H1=24,sp=(H1-H0)*60,pct=m=>Math.max(0,Math.min(100,(m-H0*60)/sp*100)),nm=now.getHours()*60+now.getMinutes();
  const live=timed.some(e=>mins(e.start)<=nm&&nm<endMins(e)&&["programa","grabacion","alquiler"].includes(e.type));
  let h="";for(let i=H0;i<=H1;i+=2)h+=`<div class="hr" style="left:${pct(i*60)}%"><b>${i===24?"0":i}h</b></div>`;
  const blocks=timed.map(e=>{const a=pct(mins(e.start)),b=pct(endMins(e)),c=evColor(e);return `<button class="blk" data-ev="${e._c}:${esc(e.id)}:${iso(now)}" style="left:${a}%;width:${Math.max(3,b-a)}%;background:${c};color:${ink(c)}">${esc(e.title)}</button>`}).join("");
  const tbc=evs.filter(e=>!e.start);
  return `<section class="piso" aria-label="Hoy en el piso"><h2>Hoy en el piso${live?' <span class="onair"><i></i>Al aire</span>':""}</h2><div class="date">${DAYS[now.getDay()]} ${nice(iso(now))}</div>
  ${timed.length?`<div class="track">${h}${blocks}${nm>=H0*60?`<div class="now" style="left:${pct(nm)}%"></div>`:""}</div><div style="height:20px"></div>`:tbc.length?"":`<div class="empty">El estudio no tiene nada cargado para hoy.</div>`}
  ${tbc.length?`<div class="empty">Sale hoy, sin horario cargado: ${tbc.map(e=>esc(e.title)).join(", ")}.</div>`:""}</section>`;
}
function viewHome(){
  const P=S.data.projects,now=new Date(),ym=iso(now).slice(0,7),w=mondayOf(now),wk=[iso(w),iso(addDays(w,6))];
  const pend=S.data.shifts.filter(s=>s.status!=="Pagada"&&shiftCalc(s).amount),due=sum(pend,s=>shiftCalc(s).amount);
  const hs=sum(S.data.shifts.filter(s=>s.date>=wk[0]&&s.date<=wk[1]),s=>shiftCalc(s).h);
  const appr=P.filter(p=>p.budgetStatus==="Para aprobar"),apprB=S.data.budgets.filter(b=>b.status==="Para aprobar");
  const gp=sum(S.data.expenses.filter(x=>x.status==="Pendiente"&&(x.currency||"ARS")==="ARS"),x=>x.amount);
  const next=[];for(let i=0;i<14&&next.length<6;i++){const d=addDays(now,i);eventsOn(d).forEach(e=>{if(next.length<6&&!e.off&&!(i===0&&e.start&&endMins(e)<now.getHours()*60+now.getMinutes()))next.push([d,e])})}
  const st=[[S.data.programs.filter(p=>p.status==="Al aire").length,"Programas al aire","programs"],[hrs(hs),"Horas trabajadas esta semana","shifts"],[money(due,"ARS"),"Jornadas por pagar","shifts",due>0],[money(gp,"ARS"),"Gastos pendientes","expenses"]];
  const miss=S.data.programs.filter(p=>p.status==="Al aire"&&(!p.start||!(p.crew||[]).length));
  return `<div class="hello"><h1>Hola, ${esc(S.me.name.split(" ")[0])}</h1><div class="roles"><span class="role">${esc(S.me.title||"Dirección")}</span></div></div>
  ${piso()}<div class="stats">${st.map(([v,l,t,a])=>`<button class="panel" data-tab="${t}" style="text-align:left;cursor:pointer"><div class="stat ${a?"alert":""}">${esc(v)}<small>${esc(l)}</small></div></button>`).join("")}</div>
  <div class="grid two"><div class="panel"><h3>Lo que viene</h3>${next.length?`<div class="list">${next.map(([d,e])=>`<button class="row" data-ev="${e._c}:${esc(e.id)}:${iso(d)}"><div class="main"><div class="t">${esc(e.title)}</div><div class="s">${DAYS[d.getDay()]} ${d.getDate()} · ${e.start?esc(span(e)):"horario a confirmar"}</div></div></button>`).join("")}</div>`:`<div class="emptybox">Nada en las próximas dos semanas.</div>`}</div>
  <div class="panel"><h3>Para resolver</h3><div class="list">${[...appr.map(p=>`<button class="row" data-open="projects:${esc(p.id)}"><div class="main"><div class="t">${esc(p.title)}</div><div class="s">Presupuesto para aprobar</div></div><div class="r">${money(budget(p).total,"ARS")}</div></button>`),...apprB.map(b=>`<button class="row" data-open="budgets:${esc(b.id)}"><div class="main"><div class="t">${esc(b.concept)}</div><div class="s">${esc(pName(b.program))} · partida para aprobar</div></div><div class="r">${money(b.amount,"ARS")}</div></button>`),...miss.map(p=>`<button class="row" data-open="programs:${esc(p.id)}"><div class="main"><div class="t">${esc(p.name)}</div><div class="s">Falta ${[!p.start&&"el horario",!(p.crew||[]).length&&"asignar equipo"].filter(Boolean).join(" y ")}</div></div></button>`)].join("")||'<div class="emptybox">Todo al día.</div>'}</div></div></div>`;
}

// ---------- agenda ----------
function viewCalendar(){
  const w=S.week,end=addDays(w,6),tk=iso(new Date()),af=S.filter.events||"";
  let days="";
  for(let i=0;i<7;i++){const d=addDays(w,i),k=iso(d);let evs=eventsOn(d);if(af)evs=evs.filter(e=>e.type===af);
    days+=`<div class="day ${k===tk?"today":""}"><h3>${DAYS[d.getDay()]} ${d.getDate()}${k===tk?" · hoy":""}</h3>${evs.length?evs.map(e=>`<button class="ev ${e.start?"":"tbc"}" style="--c:${evColor(e)}${e.off?";opacity:.5":""}" data-ev="${e._c}:${esc(e.id)}:${k}"><span class="h">${e.start?esc(e.start)+(e.end?"–"+esc(e.end):""):"A confirmar"}</span><span><b>${esc(e.title)}</b><br><span class="s">${e.off?"No sale este día":esc(EV_TYPES[e.type]||"")+(e.who?" · "+esc(e.who):"")}</span>${e.clash?'<br><span class="clash">Se pisa con otro horario</span>':""}</span></button>`).join(""):`<div class="none">Libre</div>`}</div>`}
  return `<div class="head"><h1>Agenda</h1><button class="btn" data-new="events">Agregar evento</button></div>
  <div class="chips">${[["","Todo"],...Object.entries(EV_TYPES)].map(([k,l])=>`<button class="chip" data-filter="events" data-val="${k}" aria-pressed="${af===k}">${l}</button>`).join("")}</div>
  <div class="weeknav"><button class="iconbtn" data-week="-1" aria-label="Semana anterior">‹</button><div class="lbl">${w.getDate()}${w.getMonth()!==end.getMonth()?" de "+MONTHS[w.getMonth()]:""} al ${end.getDate()} de ${MONTHS[end.getMonth()]}</div><button class="btn ghost" data-week="0">Hoy</button><button class="iconbtn" data-week="1" aria-label="Semana siguiente">›</button></div>
  <div class="week">${days}</div><p class="ro" style="margin-top:8px">Los programas al aire salen solos según su día y horario. Los proyectos de clientes, según su fecha de grabación.</p>`;
}
function openAir(id,key){
  const p=program(id);if(!p)return;const off=(p.skip||[]).includes(key),crew=p.crew||[],d=parse(key);
  const done=crew.filter(c=>S.data.shifts.some(s=>s.program===id&&s.date===key&&s.person===c.id));
  const sh=openSheet(`<div class="hero" style="${brand(p)}">${mark(p)}</div><h2>${esc(p.name)}</h2><p class="ro" style="margin-top:-6px">${DAYS[d.getDay()]} ${nice(key)} · ${p.start?esc(span(p)):"horario a confirmar"}${off?" · no sale este día":""}</p>
   <div class="panel"><h3>Jornadas del equipo</h3>${crew.length?`<div class="crew">${crew.map(c=>`<span>${esc(staffName(c.id)||c.name)}${done.includes(c)?" ✓":""}</span>`).join("")}</div>${p.start&&p.end?`<p class="ro" style="margin:10px 0 0">${done.length===crew.length?"Ya están cargadas las horas de todos.":"Carga una jornada de "+hrs((endMins(p)-mins(p.start))/60)+" para cada uno, con el valor de su ficha. Después podés ajustar cada una."}</p>`:'<p class="ro" style="margin:10px 0 0">Cargá el horario del programa para poder registrar las horas.</p>'}`:'<p class="ro" style="margin:0">Este programa no tiene equipo asignado.</p>'}</div>
   <div class="actions"><button class="btn ghost" id="skip">${off?"Volver a programarlo":"No sale este día"}</button><button class="btn ghost" id="prog">Ver programa</button><div class="grow"></div>${crew.length>done.length&&p.start&&p.end&&!off?'<button class="btn" id="mk">Cargar horas del equipo</button>':""}</div>`);
  sh.querySelector("#prog").onclick=()=>openProgram(p);
  sh.querySelector("#skip").onclick=async e=>{e.target.disabled=true;try{await S.db.collection("programs").doc(id).update({skip:off?p.skip.filter(x=>x!==key):[...(p.skip||[]),key]});closeSheet();toast(off?"Programado de nuevo":"Marcado: no sale ese día")}catch(x){e.target.disabled=false;fail(x)}};
  const mk=sh.querySelector("#mk");if(mk)mk.onclick=async()=>{mk.disabled=true;let n=0;try{for(const c of crew.filter(c=>!done.includes(c))){const s=S.data.staff.find(x=>x.id===c.id)||{};await S.db.collection("shifts").doc(`${id}_${key}_${c.id}`).set({person:c.id,date:key,program:id,task:c.role||s.role||"",start:p.start,end:p.end,rateType:s.rateType||"Por hora",rate:s.rate==null?null:s.rate,status:"Pendiente",paidAt:"",notes:"",createdAt:Date.now(),createdBy:S.me.name});n++}closeSheet();toast(n===1?"1 jornada cargada":n+" jornadas cargadas")}catch(x){mk.disabled=false;fail(x)}};
}

// ---------- programas (vista) ----------
function viewPrograms(){
  const list=boss()?allPrograms():S.data.programs.filter(p=>P_VIS.includes(p.status)).sort((a,b)=>(a.order||99)-(b.order||99));
  const card=p=>`<button class="prog" style="${brand(p)}" data-open="programs:${esc(p.id)}">${mark(p)}<div class="pi"><b>${esc(p.name)}</b><span>${esc(when(p))}</span></div></button>`;
  const sub={"Al aire":"En emisión","En proyección":"En desarrollo, a partir de 2027"};
  return `<div class="head"><h1>${boss()?"Programas":"Hola, "+esc(S.me.name.split(" ")[0])}</h1>${boss()?`<button class="btn" data-new="programs">Agregar programa</button>`:""}</div>
  ${(boss()?P_ST:P_VIS).map(st=>{const x=list.filter(p=>p.status===st);return x.length?`<h2 class="sec">${st}<small>${sub[st]||""}</small></h2><div class="progs">${x.map(card).join("")}</div>`:""}).join("")||'<div class="emptybox">Todavía no hay programas cargados.</div>'}`;
}
function openProgram(p){
  const f=[["Estado",p.status],["Día y horario",when(p)],["Lanzamiento",p.launch],["Modalidad",p.model],["Dónde sale",p.platform],["Duración",p.duration]].filter(x=>x[1]);
  let extra="";
  if(boss()){
    const m=finance(p.id,S.month),n=(S.data.programs_notes.find(x=>x.id===p.id)||{}).text;
    const sp=S.data.sponsors.filter(s=>s.program===p.id&&s.status!=="Perdido");
    extra=`<div class="panel"><h3>Números de ${monthName(S.month)}</h3><table class="money"><tr><th></th><th>Presupuestado</th><th>Real</th></tr><tr><td>Ingresos</td><td>${money(m.inc,"ARS")}</td><td>—</td></tr><tr><td>Costos</td><td>${money(m.cost,"ARS")}</td><td>${money(m.real,"ARS")}</td></tr></table><p class="ro" style="margin:10px 0 0">${hrs(m.h)} trabajadas. El real suma jornadas y gastos asignados al programa.</p></div>
    ${sp.length?`<div class="panel"><h3>Sponsors</h3><div class="crew">${sp.map(s=>`<span>${esc(s.brand)} · ${esc(s.status)}</span>`).join("")}</div></div>`:""}${n?`<div class="panel"><h3>Notas internas</h3><div style="white-space:pre-line">${esc(n)}</div></div>`:""}`;
  }
  const crew=p.crew||[];
  const sh=openSheet(`<div class="hero" style="${brand(p)}">${mark(p)}</div><h2>${esc(p.name)}</h2>
   <dl class="facts">${p.format?`<div class="full"><dd style="font-weight:400">${esc(p.format)}</dd></div>`:""}${f.map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join("")}</dl>
   ${crew.length?`<div class="panel"><h3>Equipo asignado</h3><div class="crew">${crew.map(c=>`<span>${esc(staffName(c.id)||c.name)}</span>`).join("")}</div></div>`:""}${extra}
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cerrar</button>${boss()?'<button class="btn" id="ed">Editar y asignar equipo</button>':""}</div>`);
  sh.querySelector("#x").onclick=closeSheet;const ed=sh.querySelector("#ed");if(ed)ed.onclick=()=>openForm("programs",p);
}

// ---------- meses ----------
const monthNav=()=>`<div class="weeknav"><button class="iconbtn" data-month="-1" aria-label="Mes anterior">‹</button><div class="lbl">${monthName(S.month)}</div><button class="iconbtn" data-month="1" aria-label="Mes siguiente">›</button></div>`;

// ---------- jornadas ----------
function viewShifts(){
  const all=S.data.shifts.filter(s=>(s.date||"").slice(0,7)===S.month),who=S.filter.shifts||"";
  const by={};all.forEach(s=>{const c=shiftCalc(s),b=by[s.person]||(by[s.person]={h:0,due:0,paid:0,n:0});b.h+=c.h;b.n++;b[s.status==="Pagada"?"paid":"due"]+=c.amount});
  const ids=Object.keys(by).sort((a,b)=>staffName(a).localeCompare(staffName(b))),list=all.filter(s=>!who||s.person===who).sort((a,b)=>(b.date+b.start).localeCompare(a.date+a.start));
  const T=k=>sum(ids,i=>by[i][k]);
  return `<div class="head"><h1>Jornadas y horas</h1><button class="btn" data-new="shifts">Agregar jornada</button></div>${monthNav()}
  ${ids.length?`<div class="panel"><div class="scroll"><table class="money"><tr><th>Persona</th><th>Horas</th><th>A pagar</th><th>Pagado</th></tr>${ids.map(i=>`<tr><td>${esc(staffName(i)||"Sin nombre")}</td><td>${hrs(by[i].h)}</td><td>${money(by[i].due,"ARS")}</td><td>${money(by[i].paid,"ARS")}</td></tr>`).join("")}<tr class="tot"><td>Total</td><td>${hrs(T("h"))}</td><td>${money(T("due"),"ARS")}</td><td>${money(T("paid"),"ARS")}</td></tr></table></div><div class="actions"><button class="btn ghost" id="copyLiq">Copiar resumen del mes</button></div></div>
  <div class="chips" style="margin-top:14px"><button class="chip" data-filter="shifts" data-val="" aria-pressed="${!who}">Todos</button>${ids.map(i=>`<button class="chip" data-filter="shifts" data-val="${esc(i)}" aria-pressed="${who===i}">${esc(staffName(i))}</button>`).join("")}</div>
  <div class="list">${list.map(s=>{const c=shiftCalc(s);return `<div class="rowline"><button class="row" data-open="shifts:${esc(s.id)}"><div class="main"><div class="t">${esc(staffName(s.person)||"Sin nombre")}</div><div class="s">${esc([nice(s.date),span(s),hrs(c.h),pName(s.program),s.task].filter(Boolean).join(" · "))}</div></div><div class="r">${c.amount?money(c.amount,"ARS"):s.rateType==="Sin cargo"?"Sin cargo":"Falta valor"}<small class="${stClass(s.status)}">${esc(s.status)}</small></div></button>${s.status!=="Pagada"&&c.amount?`<button class="pay" data-pay="${esc(s.id)}">Pagar</button>`:""}</div>`}).join("")}</div>`
  :`<div class="emptybox">No hay jornadas en ${monthName(S.month)}. Cargalas de a una, o desde la Agenda tocando un programa: se cargan juntas las del equipo asignado.</div>`}`;
}
function copyLiq(){
  const by={};S.data.shifts.filter(s=>(s.date||"").slice(0,7)===S.month).forEach(s=>{const c=shiftCalc(s),b=by[s.person]||(by[s.person]={h:0,due:0,paid:0});b.h+=c.h;b[s.status==="Pagada"?"paid":"due"]+=c.amount});
  const t="NEXO Studios · Jornadas de "+monthName(S.month)+"\n"+Object.keys(by).map(i=>`${staffName(i)}: ${hrs(by[i].h)} · a pagar ${money(by[i].due,"ARS")} · pagado ${money(by[i].paid,"ARS")}`).join("\n");
  navigator.clipboard.writeText(t).then(()=>toast("Resumen copiado"),()=>toast("No se pudo copiar"));
}

// ---------- presupuestos ----------
function finance(pid,ym){
  const B=S.data.budgets.filter(b=>b.program===pid&&(b.month===ym||(b.repeat==="mensual"&&b.month<=ym))),sh=S.data.shifts.filter(s=>s.program===pid&&(s.date||"").slice(0,7)===ym),ex=S.data.expenses.filter(x=>x.program===pid&&(x.date||"").slice(0,7)===ym&&(x.currency||"ARS")==="ARS");
  return{B,inc:sum(B.filter(b=>b.kind==="Ingreso"),b=>b.amount),cost:sum(B.filter(b=>b.kind!=="Ingreso"),b=>b.amount),real:sum(sh,s=>shiftCalc(s).amount)+sum(ex,x=>x.amount),h:sum(sh,s=>shiftCalc(s).h)};
}
function viewBudgets(){
  const seg=`<div class="seg">${[["programas","Programas"],["clientes","Clientes"]].map(([k,l])=>`<button class="chip" data-seg="${k}" aria-pressed="${S.seg===k}">${l}</button>`).join("")}</div>`;
  if(S.seg==="clientes"){
    const P=[...S.data.projects].filter(p=>p.stage!=="Cerrado"||p.budgetStatus!=="Pagado").sort((a,b)=>BUDGET_ST.indexOf(a.budgetStatus)-BUDGET_ST.indexOf(b.budgetStatus));
    return `<div class="head"><h1>Presupuestos</h1><button class="btn" data-new="projects">Nuevo presupuesto</button></div>${seg}${P.length?`<div class="list">${P.map(p=>`<button class="row" data-open="projects:${esc(p.id)}"><div class="main"><div class="t">${esc(p.title)}</div><div class="s">${esc([p.client,p.vertical].filter(Boolean).join(" · "))}</div></div><div class="r">${money(budget(p).total,"ARS")}<small class="${stClass(p.budgetStatus)}">${esc(p.budgetStatus)}</small></div></button>`).join("")}</div>`:'<div class="emptybox">Todavía no hay presupuestos de clientes.</div>'}<div class="actions"><button class="btn ghost" id="ratesBtn">Tarifas de estudio</button></div>`;
  }
  const rows=allPrograms().map(p=>[p,finance(p.id,S.month)]).filter(([p,m])=>p.status==="Al aire"||m.B.length||m.real),T=k=>sum(rows,r=>r[1][k]),items=rows.flatMap(([p,m])=>m.B);
  return `<div class="head"><h1>Presupuestos</h1><button class="btn" data-new="budgets">Agregar partida</button></div>${seg}${monthNav()}
  <div class="panel"><div class="scroll"><table class="money"><tr><th>Programa</th><th>Ingresos</th><th>Costo previsto</th><th>Costo real</th><th>Resultado</th></tr>${rows.map(([p,m])=>`<tr><td>${esc(p.name)}</td><td>${money(m.inc,"ARS")}</td><td>${money(m.cost,"ARS")}</td><td class="${m.cost&&m.real>m.cost?"st-bad":""}">${money(m.real,"ARS")}</td><td>${money(m.inc-m.real,"ARS")}</td></tr>`).join("")}<tr class="tot"><td>Total</td><td>${money(T("inc"),"ARS")}</td><td>${money(T("cost"),"ARS")}</td><td>${money(T("real"),"ARS")}</td><td>${money(T("inc")-T("real"),"ARS")}</td></tr></table></div><p class="ro" style="margin:10px 0 0">El costo real suma las jornadas y los gastos en pesos asignados a cada programa. Resultado: ingresos previstos menos costo real.</p></div>
  <h2 class="sec">Partidas</h2>${items.length?`<div class="list">${items.map(b=>`<button class="row" data-open="budgets:${esc(b.id)}"><div class="main"><div class="t">${esc(b.concept)}</div><div class="s">${esc(pName(b.program))} · ${esc(b.kind)}${b.repeat==="mensual"?" · todos los meses":""}</div></div><div class="r">${money(b.amount,"ARS")}<small class="${stClass(b.status)}">${esc(b.status)}</small></div></button>`).join("")}</div>`:`<div class="emptybox">Sin partidas en ${monthName(S.month)}.</div>`}`;
}
function openRates(){
  const r=rates(),F=[["hourTech","Hora técnica ($)"],["hourFull","Hora completa, con producción ($)"],["minHours","Jornada mínima (h)"],["deposit","Seña (%)"],["validity","Validez (días)"]];
  const sh=openSheet(`<h2>Tarifas de estudio</h2><form class="form" id="rf">${F.map(([k,l])=>`<label class="full" for="r_${k}">${l}<input id="r_${k}" type="number" inputmode="decimal" min="0" step="any" value="${esc(r[k])}"></label>`).join("")}</form><p class="ro" style="margin:10px 0 0">Al cambiarlas se recalculan todos los presupuestos de clientes por hora.</p><div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar tarifas</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;
  sh.querySelector("#ok").onclick=async e=>{e.target.disabled=true;const d={};F.forEach(([k])=>d[k]=Number(sh.querySelector("#r_"+k).value||0));try{await S.db.doc("config/rates").set(d);closeSheet();toast("Tarifas guardadas")}catch(x){e.target.disabled=false;fail(x)}};
}

// ---------- listas ----------
const LIST={
  projects:{fk:"vertical",sort:(a,b)=>(a.date||"9999").localeCompare(b.date||"9999"),row:p=>({t:p.title,s:[p.client,p.vertical,p.date?nice(p.date):""],r:money(budget(p).total,"ARS"),st:p.budgetStatus,circ:1})},
  sponsors:{fk:"status",sort:(a,b)=>(b.date||"").localeCompare(a.date||""),row:x=>({t:x.brand,s:[pName(x.program),x.sector,x.next],r:money(x.value,x.currency),st:x.status})},
  ads:{fk:"status",sort:(a,b)=>(b.start||"").localeCompare(a.start||""),row:x=>({t:x.name,s:[x.platform,x.target,x.start?nice(x.start)+(x.end?" al "+nice(x.end):""):""],r:money(x.budget,x.currency),st:x.status})},
  expenses:{fk:"category",sort:(a,b)=>(b.date||"").localeCompare(a.date||""),row:x=>({t:x.concept,s:[nice(x.date),pName(x.program),x.category,x.paidBy],r:money(x.amount,x.currency),st:x.status})},
  equipment:{fk:"category",sort:(a,b)=>(a.category||"").localeCompare(b.category||"")||(a.name||"").localeCompare(b.name||""),row:x=>({t:(x.qty>1?x.qty+" × ":"")+x.name,s:[x.category,x.sector,x.owner],r:x.valueUSD?money(x.valueUSD,"USD"):"",st:x.status})},
  staff:{fk:"kind",sort:(a,b)=>(a.order||99)-(b.order||99)||(a.name||"").localeCompare(b.name||""),row:x=>{const n=allPrograms().filter(p=>(p.crew||[]).some(c=>c.id===x.id)&&P_VIS.includes(p.status)).map(p=>p.name);return{t:x.name,s:[x.role,n.length?"Asignado a "+n.join(", "):"",x.contact],r:x.rate?money(x.rate,"ARS"):"",st:x.kind}}}
};
function circuit(p){const i=STAGES.indexOf(p.stage);return `<div class="circuit" role="img" aria-label="Etapa: ${esc(p.stage||"")}">${STAGES.slice(0,4).map((s,k)=>`<i class="${k<=i?"on":""}"></i>`).join("")}</div>`}
function viewList(c){
  const sc=SCHEMAS[c],cfg=LIST[c],fv=S.filter[c]||"",field=sc.fields.find(f=>f.k===cfg.fk);
  let items=[...S.data[c]].sort(cfg.sort);if(fv)items=items.filter(x=>x[cfg.fk]===fv);
  if(S.q){const q=norm(S.q);items=items.filter(x=>norm(Object.values(cfg.row(x)).flat().join(" ")+" "+(x.notes||"")).includes(q))}
  const opts=field.o.filter(o=>S.data[c].some(x=>x[cfg.fk]===o));let extra="";
  if(c==="expenses"&&items.length){const t=cur=>sum(items.filter(x=>(x.currency||"ARS")===cur),x=>x.amount);extra=`<div class="notice">Total de lo que ves: <b>${money(t("ARS"),"ARS")}</b>${t("USD")?` y <b>${money(t("USD"),"USD")}</b>`:""}</div>`}
  if(c==="projects")extra=`<div class="notice"><b>Nexo Produce</b> lo lleva Fabricio y <b>Nexo Social Media</b>, Micaela. Cada proyecto pasa de Dirección a Producción, y de ahí a Técnica.</div>`;
  return `<div class="head"><h1>${MOD[c]}</h1><button class="btn" data-new="${c}">Agregar ${sc.one}</button></div>${extra}
  <input class="search" type="search" placeholder="Buscar" value="${esc(S.q)}" id="q" aria-label="Buscar">
  ${opts.length>1?`<div class="chips"><button class="chip" data-filter="${c}" data-val="" aria-pressed="${!fv}">Todo</button>${opts.map(o=>`<button class="chip" data-filter="${c}" data-val="${esc(o)}" aria-pressed="${fv===o}">${esc(o)}</button>`).join("")}</div>`:""}
  ${items.length?`<div class="list">${items.map(x=>{const r=cfg.row(x);return `<button class="row" data-open="${c}:${esc(x.id)}"><div class="main"><div class="t">${esc(r.t)}</div><div class="s">${esc(r.s.filter(Boolean).join(" · "))}</div>${r.circ?circuit(x):""}</div><div class="r">${esc(r.r)}${r.st?`<small class="${stClass(r.st)}">${esc(r.st)}</small>`:""}</div></button>`}).join("")}</div>`:`<div class="emptybox">${S.data[c].length?"Nada coincide con la búsqueda.":`Todavía no hay nada cargado. Tocá “Agregar ${sc.one}”.`}</div>`}`;
}

// ---------- bind ----------
function bindApp(root){
  const on=(s,f)=>root.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
  on("[data-tab]",b=>{S.tab=b.dataset.tab;S.q="";render();window.scrollTo(0,0)});
  on("[data-open]",b=>{const [c,id]=b.dataset.open.split(":");open(c,id)});
  on("[data-ev]",b=>{const [c,id,k]=b.dataset.ev.split(":");c==="air"?openAir(id,k):open(c,id)});
  on("[data-new]",b=>openForm(b.dataset.new,null));
  on("[data-filter]",b=>{S.filter[b.dataset.filter]=b.dataset.val;render()});
  on("[data-seg]",b=>{S.seg=b.dataset.seg;render()});
  on("[data-week]",b=>{const n=+b.dataset.week;S.week=n?addDays(S.week,7*n):mondayOf(new Date());render()});
  on("[data-month]",b=>{S.month=shiftMonth(S.month,+b.dataset.month);S.filter.shifts="";render()});
  on("[data-pay]",async b=>{b.disabled=true;try{await S.db.collection("shifts").doc(b.dataset.pay).update({status:"Pagada",paidAt:iso(new Date()),updatedBy:S.me.name,updatedAt:Date.now()});toast("Jornada pagada")}catch(x){b.disabled=false;fail(x)}});
  on("#copyLiq",copyLiq);on("#ratesBtn",openRates);on("#moreBtn",openMore);on("#meBtn",openMore);
  const q=root.querySelector("#q");if(q)q.oninput=()=>{S.q=q.value;const pos=q.selectionStart;render();const n=$("q");n.focus();try{n.setSelectionRange(pos,pos)}catch(e){}};
}
function open(c,id){if(c==="programs"){const p=program(id);if(p&&(boss()||P_VIS.includes(p.status)))openProgram(p);return}if(!boss())return;const it=S.data[c].find(x=>x.id===id);if(it)openForm(c,it)}
function openSheet(html){const d=$("dlg"),sh=$("sheet");S.form=null;sh.innerHTML=html;if(!d.open)d.showModal();sh.scrollTop=0;d.onclick=e=>{if(e.target===d&&!S.form)d.close()};return sh}
function closeSheet(){$("dlg").close()}
function fail(e){const c=e&&e.code;toast(c==="permission_denied"||c==="invalid_argument"?"Tu cuenta de Claude no tiene permiso para guardar":c==="quota_exceeded"?"La base llegó a su límite":"No se pudo guardar. Probá de nuevo.")}
function openMore(){
  const sh=openSheet(`<h2>${esc(S.me.name)}</h2><p class="ro" style="margin:-6px 0 14px">${esc(S.me.title||"")}</p><div class="menu">
   ${boss()?Object.keys(MOD).map(m=>`<button data-go="${m}">${MOD[m]}<span>›</span></button>`).join("")+'<button id="mTeam">Usuarios y contraseñas<span>›</span></button>':""}
   <button id="mTheme">Cambiar tema claro / oscuro<span>◐</span></button><button id="mOut" style="color:var(--red)">Cerrar sesión</button></div>`);
  sh.querySelectorAll("[data-go]").forEach(b=>b.onclick=()=>{S.tab=b.dataset.go;S.q="";closeSheet();window.scrollTo(0,0)});
  const t=sh.querySelector("#mTeam");if(t)t.onclick=openUsers;
  sh.querySelector("#mTheme").onclick=toggleTheme;sh.querySelector("#mOut").onclick=logout;
}
function openUsers(){
  const L=users(),sh=openSheet(`<h2>Usuarios y contraseñas</h2><div class="list">${L.map((m,i)=>`<button class="row" data-m="${i}"><div class="main"><div class="t">${esc(m.name)}</div><div class="s">${m.profile==="direccion"?"Acceso general":"Solo programas al aire y en proyección"}</div></div></button>`).join("")}</div>
  <p class="ro" style="margin:12px 0 0">${WEB?"Al cambiar una contraseña se cierran las sesiones abiertas de esa persona.":`Dirección tiene que tener el link compartido como Editor. Los demás, como Lector: así la base no les entrega presupuestos, jornadas ni gastos.`}</p>
  <div class="actions"><button class="btn ghost" id="add">Agregar usuario</button><div class="grow"></div><button class="btn ghost" id="x">Cerrar</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;sh.querySelector("#add").onclick=()=>openUser(null);
  sh.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>openUser(L[+b.dataset.m]));
}
function openUser(m){
  const v=m||{},self=m&&m.id===S.me.id&&m._c===S.me._c;
  const sh=openSheet(`<h2>${m?esc(m.name):"Nuevo usuario"}</h2><form class="form"><label class="full" for="un">Nombre completo (es el usuario)<input id="un" value="${esc(v.name||"")}"></label><label class="full" for="ut">Cargo<input id="ut" value="${esc(v.title||"")}"></label>
  ${m?"":`<label class="full" for="up">Acceso<select id="up"><option value="guests">Solo programas al aire y en proyección</option><option value="team">General, a todo</option></select></label>`}
  <label class="full" for="uw">${m?"Contraseña nueva (vacía: no cambia)":"Contraseña"}<input id="uw" type="password" autocomplete="new-password"></label></form>
  <div class="actions">${m&&!self?'<button class="btn danger" id="del">Quitar usuario</button>':""}<div class="grow"></div><button class="btn ghost" id="x">Volver</button><button class="btn" id="ok">Guardar</button></div>`);
  sh.querySelector("#x").onclick=openUsers;
  sh.querySelector("#ok").onclick=async e=>{const name=$("un").value.trim(),w=$("uw").value;if(!name)return toast("Falta el nombre");if(!m&&!w||w&&w.length<8)return toast("La contraseña necesita al menos 8 caracteres");
    if(users().some(u=>norm(u.name)===norm(name)&&!(m&&u.id===m.id&&u._c===m._c)))return toast("Ya hay un usuario con ese nombre");
    e.target.disabled=true;if(WEB){try{await WEB.saveUser({col:m?m._c:$("up").value,id:m&&m.id,name,title:$("ut").value,clave:w});toast("Usuario guardado");openUsers()}catch(x){e.target.disabled=false;toast(x.message)}return}
    try{const d={name,title:$("ut").value.trim()};if(w){d.salt=newSalt();d.passHash=await hashPass(w,d.salt)}if(m)await S.db.collection(m._c).doc(m.id).update(d);else await S.db.collection($("up").value).add(Object.assign({order:99},d));toast("Usuario guardado");openUsers()}catch(x){e.target.disabled=false;fail(x)}};
  const del=sh.querySelector("#del");if(del)del.onclick=async()=>{if(!del.dataset.s){del.dataset.s=1;del.textContent="Tocá de nuevo para quitar";return}try{if(WEB)await WEB.saveUser({borrar:1,col:m._c,id:m.id});else await S.db.collection(m._c).doc(m.id).delete();toast("Usuario quitado");openUsers()}catch(x){fail(x)}};
}

// ---------- formularios ----------
function shrinkLogo(file){return new Promise((ok,no)=>{const u=URL.createObjectURL(file),im=new Image();im.onload=()=>{let w=360;for(;;){const k=Math.min(1,w/im.width,240/im.height),c=document.createElement("canvas");c.width=Math.max(1,Math.round(im.width*k));c.height=Math.max(1,Math.round(im.height*k));c.getContext("2d").drawImage(im,0,0,c.width,c.height);let d=c.toDataURL("image/webp",.8);if(d.length<70000||w<100){URL.revokeObjectURL(u);return ok(d)}w*=.75}};im.onerror=()=>{URL.revokeObjectURL(u);no()};im.src=u})}
function openForm(c,item,draft){
  const sc=SCHEMAS[c],v=Object.assign({},item||DEFAULTS[c](),draft||{});let logo=v.logo||"";
  if(c==="programs"&&item&&!draft)v.notes=(S.data.programs_notes.find(x=>x.id===item.id)||{}).text||"";
  const field=f=>{
    const val=v[f.k]==null?"":v[f.k],id="f_"+f.k,cl=f.full?"full":"";
    if(f.t==="budget"||f.t==="calc")return `<div class="budget" id="calc"></div>`;
    if(f.t==="checks"){const o=val||{};return `<fieldset class="full"><legend>${esc(f.l)}</legend>${f.o.map(([k,l])=>`<label class="ck"><input type="checkbox" name="${f.k}.${k}" ${o[k]?"checked":""}>${esc(l)}</label>`).join("")}</fieldset>`}
    if(f.t==="crew"){const on=(val||[]).map(x=>x.id);return `<fieldset class="full"><legend>${esc(f.l)}</legend>${[...S.data.staff].filter(s=>s.kind!=="Inversor").sort(LIST.staff.sort).map(s=>`<label class="ck"><input type="checkbox" name="crew" value="${esc(s.id)}" ${on.includes(s.id)?"checked":""}>${esc(s.name)}${s.role?" · "+esc(s.role):""}</label>`).join("")}</fieldset>`}
    if(f.t==="logo")return `<label class="full" for="${id}">Logo (si no hay, se muestra el nombre)<input type="file" id="${id}" accept="image/*"></label>`;
    let input;
    if(f.t==="select"||f.t==="program"||f.t==="person"){
      let o=f.o,ol=f.ol,blank=f.blank;
      if(f.t==="program"){const P=allPrograms().filter(p=>p.status!=="Archivado"||p.id===val);o=P.map(p=>p.id);ol=Object.fromEntries(P.map(p=>[p.id,p.name]));blank=1}
      if(f.t==="person"){const P=[...S.data.staff].sort(LIST.staff.sort);o=P.map(p=>p.id);ol=Object.fromEntries(P.map(p=>[p.id,p.name]));blank=1}
      input=`<select id="${id}" name="${f.k}">${blank?'<option value="">—</option>':""}${o.map(x=>`<option value="${esc(x)}" ${String(val)===x?"selected":""}>${esc(ol?ol[x]:x)}</option>`).join("")}${val!==""&&!o.includes(String(val))?`<option value="${esc(val)}" selected>${esc(val)}</option>`:""}</select>`}
    else if(f.t==="textarea")input=`<textarea id="${id}" name="${f.k}">${esc(val)}</textarea>`;
    else input=`<input id="${id}" name="${f.k}" type="${f.t}" value="${esc(f.t==="color"?hex6(val,"#001A70"):val)}" ${f.ph?`placeholder="${esc(f.ph)}"`:""} ${f.t==="number"?'inputmode="decimal" step="any" min="0"':""}>`;
    return `<label class="${cl}" for="${id}">${esc(f.l)}${input}</label>`;
  };
  const sh=openSheet(`<h2>${item?esc(item.title||item.name||item.brand||item.concept||staffName(item.person)||sc.one):(["partida","jornada","pauta","persona"].includes(sc.one)?"Nueva ":"Nuevo ")+sc.one}</h2>
   ${item&&item.updatedBy?`<p class="ro" style="margin:-6px 0 12px">Última modificación: ${esc(item.updatedBy)}${item.approvedBy?` · Aprobó: ${esc(item.approvedBy)}`:""}</p>`:""}
   <form class="form" id="f" novalidate>${sc.fields.map(field).join("")}</form>
   <div class="actions">${item&&c!=="programs"?'<button class="btn danger" id="del">Borrar</button>':""}<div class="grow"></div><button class="btn ghost" id="cancel">Cancelar</button>${item&&(item.budgetStatus==="Para aprobar"||c==="budgets"&&item.status==="Para aprobar")?'<button class="btn gold" id="approve">Aprobar</button>':""}<button class="btn" id="save">${item?"Guardar cambios":"Guardar"}</button></div>`);
  const form=sh.querySelector("#f");
  const collect=()=>{const fd=new FormData(form),d={};for(const f of sc.fields){if(f.t==="budget"||f.t==="calc")continue;
    if(f.t==="checks"){d[f.k]={};f.o.forEach(([k])=>d[f.k][k]=form.querySelector(`[name="${f.k}.${k}"]`).checked);continue}
    if(f.t==="crew"){d.crew=fd.getAll("crew").map(id=>({id,name:staffName(id)}));continue}
    if(f.t==="logo"){d.logo=logo;continue}
    let x=(fd.get(f.k)||"").toString().trim();if(f.t==="number")x=x===""?null:Number(x.replace(",","."));d[f.k]=x}return d};
  S.form={c,id:item?item.id:null,collect};
  const upd=()=>{const b=sh.querySelector("#calc");if(!b)return;const d=collect();
    if(c==="shifts"){const x=shiftCalc(d);b.innerHTML=`<div class="ln"><span>Horas</span><b>${hrs(x.h)}</b></div><div class="ln tot"><span>Total de la jornada</span><span>${money(x.amount,"ARS")}</span></div>`;return}
    const x=budget(d);b.innerHTML=`${x.h?`<div class="ln"><span>${x.h} h × ${money(x.rate,"ARS")}</span><b>${money(x.base,"ARS")}</b></div>`:""}${x.ex?`<div class="ln"><span>Abono o adicionales</span><b>${money(x.ex,"ARS")}</b></div>`:""}<div class="ln tot"><span>Total</span><span>${money(x.total,"ARS")}</span></div><div class="ln"><span>Seña ${x.r.deposit}%</span><b>${money(x.dep,"ARS")}</b></div><div class="note">Jornada mínima ${x.r.minHours} h · validez ${x.r.validity} días · IVA a definir. Sin horas, cuenta solo el abono.</div>`};
  upd();form.oninput=upd;
  form.onsubmit=e=>e.preventDefault();
  if(c==="shifts")form.querySelector('[name="person"]').onchange=e=>{const s=S.data.staff.find(x=>x.id===e.target.value);if(s&&s.rateType){form.elements.rateType.value=s.rateType;form.elements.rate.value=s.rate==null?"":s.rate}upd()};
  const lf=sh.querySelector("#f_logo");if(lf)lf.onchange=async()=>{if(!lf.files[0])return;try{logo=await shrinkLogo(lf.files[0]);toast("Logo listo. Guardá para aplicarlo.")}catch(e){toast("No se pudo leer esa imagen")}};
  sh.querySelector("#cancel").onclick=closeSheet;
  const save=async(extra,btn,msg)=>{
    const d=Object.assign(collect(),extra||{}),miss=sc.fields.find(f=>f.req&&(d[f.k]===""||d[f.k]==null));if(miss)return toast("Falta completar: "+miss.l);
    if(d.start&&d.end&&d.start===d.end)return toast("El inicio y el fin no pueden ser iguales");
    if(c==="projects"&&d.budgetStatus==="Aprobado"&&!d.approvedBy&&!(item&&item.budgetStatus==="Aprobado")){d.approvedBy=S.me.name;d.approvedAt=Date.now()}
    if(c==="shifts"&&d.status==="Pagada"&&!d.paidAt)d.paidAt=iso(new Date());
    const keep=item?Object.assign({},item):{createdAt:Date.now(),createdBy:S.me.name};delete keep.id;
    const out=Object.assign(keep,d,{updatedAt:Date.now(),updatedBy:S.me.name});btn.disabled=true;
    try{
      if(c==="programs"){
        const notes=out.notes;delete out.notes;const ref=item?item.id:S.db.collection("programs").doc().id,to=P_VIS.includes(out.status)?"programs":"programs_off",other=to==="programs"?"programs_off":"programs";
        if(!item)out.order=50;
        await S.db.collection(to).doc(ref).set(out);if(item&&S.data[other].some(x=>x.id===ref))await S.db.collection(other).doc(ref).delete();
        await S.db.collection("programs_notes").doc(ref).set({text:notes||""});
      }else if(item)await S.db.collection(c).doc(item.id).set(out);else await S.db.collection(c).add(out);
      closeSheet();toast(msg||(item?"Cambios guardados":"Listo, quedó cargado"));
    }catch(x){btn.disabled=false;fail(x)}
  };
  const sv=sh.querySelector("#save");sv.onclick=()=>save(null,sv);
  const ap=sh.querySelector("#approve");if(ap)ap.onclick=()=>save(Object.assign({approvedBy:S.me.name,approvedAt:Date.now()},c==="budgets"?{status:"Aprobado"}:{budgetStatus:"Aprobado"}),ap,"Aprobado");
  const del=sh.querySelector("#del");if(del)del.onclick=async()=>{if(!del.dataset.s){del.dataset.s=1;del.textContent="Tocá de nuevo para borrar";return}try{await S.db.collection(c).doc(item.id).delete();closeSheet();toast("Borrado")}catch(x){fail(x)}};
}

// ---------- datos ----------
function changed(){
  if($("dlg").open)return;
  render();
  const r=S.restore;if(r&&boss()&&ADMIN_COLS.every(c=>S.loaded[c])){S.restore=null;const it=r.id&&(r.c==="programs"?program(r.id):S.data[r.c].find(x=>x.id===r.id));if(!r.id||it)openForm(r.c,it||null,r.data)}
}
// La base no avisa "sin permiso": lo que la cuenta no puede leer llega vacío. Por eso el nivel se pregunta con canEdit().
function sub(c,after){S.db.collection(c).onSnapshot(s=>{const soft=s.metadata&&s.metadata.fromCache;if(soft&&!s.docs.length)return;S.data[c]=s.docs.map(d=>Object.assign({},d.data(),{id:d.id}));S.loaded[c]=1;after&&after();changed()},()=>{S.loaded[c]=1;after&&after();changed()})}
let adminOn=false;
function subscribeAdmin(){if(adminOn)return;adminOn=true;if(WEB)["team","guests"].forEach(c=>sub(c));ADMIN_COLS.forEach(c=>sub(c));S.db.doc("config/rates").onSnapshot(s=>{S.rates=s.exists?s.data():null;changed()},()=>{})}
$("dlg").addEventListener("close",()=>{S.form=null;if(S.me)changed()});
async function start(state){
  if(state&&state.tab){S.tab=state.tab;S.month=state.month||S.month;S.restore=state.form||null}
  render();
  if(WEB){
    S.db=WEB.db;WEB.onExpire(()=>location.reload());
    let me=null;try{me=await WEB.session()}catch(e){toast(e.message||"No se pudo conectar")}
    S.dbState="ready";sub("programs");
    if(me){login(me);WEB.start()}else render();
    return;
  }
  let db=null;try{db=window.claude?await claude.use("db"):null}catch(e){}
  if(!db){S.dbState="none";render();return}
  S.db=db;try{const u=await claude.use("user");if(u)S.canEdit=await u.canEdit()}catch(e){}
  const sid=readSession();let first=true;
  const auth=()=>{
    if(!S.loaded.team||!S.loaded.guests)return;
    if(S.me){const m=users().find(u=>u._c===S.me._c&&u.id===S.me.id);if(m)S.me=m;else{clearSession();S.me=null}}
    else if(first&&sid){const m=users().find(u=>u._c+"/"+u.id===sid);if(m){S.me=m;if(boss())subscribeAdmin()}}
    first=false;S.dbState="ready";
  };
  ["team","guests"].forEach(c=>sub(c,auth));sub("programs");
}
const hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(()=>({tab:S.tab,month:S.month,form:S.form?{c:S.form.c,id:S.form.id,data:S.form.collect()}:null}));
if(hot&&hot.ready)hot.ready(start);else start(hot&&hot.data);
})();
