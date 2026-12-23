(function(){
"use strict";
const IMG=/*LOGOS*/{};
const WEB=window.NEXO_WEB||null; // presente solo en la web propia (web.js)

// ---------- perfiles ----------
// direccion: ve y edita todo (colección "team", solo legible por Editores del artifact)
// lectura:   solo la grilla del mes y los horarios libres (colección "guests")
// Los permisos reales están en las reglas de la base: ver README.
const MOD={home:"Inicio",events:"Agenda",programs:"Programas",shifts:"Jornadas y horas",reports:"Reportes",invoices:"Facturación",fees:"Pagos y tarifas",budgets:"Presupuestos",projects:"Clientes",expenses:"Gastos",sponsors:"Sponsors",ads:"Pautas",staff:"Personal",equipment:"Equipamiento"};
if(WEB)MOD.audit="Auditoría";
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
const FREQ=["Semanal","Quincenal","Mensual","Fechas puntuales"];
const UNIT={hora:"Por hora",emision:"Por programa",mes:"Por mes"};
const INV_ST=["A facturar","Facturada","Cobrada","No se cobra"];
const OPEN=[480,1440]; // el estudio abre todos los días de 8 a 00

const SCHEMAS={
  programs:{one:"programa",fields:[
    {k:"name",l:"Nombre",t:"text",req:1,full:1},
    {k:"status",l:"Estado",t:"select",o:P_ST},
    {k:"model",l:"Modalidad",t:"select",o:["Cliente","Coproducción","Directo Nexo"],blank:1},
    {k:"partner",l:"Cliente o coproductor",t:"text"},{k:"contact",l:"Teléfono o mail",t:"text"},
    {k:"share",l:"Qué se acordó (reparto, forma de pago)",t:"text",full:1},
    {k:"logo",l:"Logo",t:"logo",full:1},
    {k:"freq",l:"Frecuencia",t:"select",o:FREQ,req:1},
    {k:"day",l:"Día de emisión",t:"select",o:["1","2","3","4","5","6","0"],ol:DAYS,blank:1},
    {k:"from",l:"Primera emisión",t:"date"},{k:"hours",l:"Horas por programa",t:"number"},
    {k:"start",l:"Desde",t:"time"},{k:"end",l:"Hasta",t:"time"},
    {k:"_fee",l:"Costo del servicio ($)",t:"number"},{k:"_unit",l:"Se cobra",t:"select",o:Object.keys(UNIT),ol:UNIT},
    {k:"_cost",l:"Costo operativo por mes ($)",t:"number"},{k:"_prod",l:"Producción por mes ($)",t:"number"},
    {k:"ig",l:"Instagram",t:"text",ph:"@usuario"},{k:"tt",l:"TikTok",t:"text",ph:"@usuario"},
    {k:"yt",l:"YouTube",t:"text",ph:"@canal"},{k:"web",l:"Otra red o web",t:"text"},
    {k:"platform",l:"Dónde sale",t:"text"},{k:"launch",l:"Lanzamiento (si no hay fecha)",t:"text",ph:"Ej.: marzo 2027"},
    {k:"format",l:"De qué se trata",t:"textarea",full:1},
    {k:"crew",l:"Equipo asignado",t:"crew",full:1},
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
  invoices:{one:"factura",fields:[
    {k:"concept",l:"Concepto",t:"text",req:1,full:1},
    {k:"program",l:"Programa",t:"program"},{k:"sponsor",l:"Sponsor",t:"sponsor"},
    {k:"client",l:"Otro cliente",t:"text",full:1},
    {k:"date",l:"Fecha",t:"date",req:1},{k:"number",l:"N.º de factura",t:"text"},
    {k:"amount",l:"Monto",t:"number",req:1},{k:"currency",l:"Moneda",t:"select",o:["ARS","USD"]},
    {k:"status",l:"Estado",t:"select",o:INV_ST},{k:"due",l:"Vence",t:"date"},
    {k:"paidAt",l:"Fecha de cobro",t:"date"},{k:"method",l:"Cómo pagó",t:"text"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  sponsors:{one:"sponsor",fields:[
    {k:"brand",l:"Marca",t:"text",req:1,full:1},
    {k:"sector",l:"Rubro",t:"text"},{k:"contact",l:"Contacto",t:"text"},
    {k:"program",l:"Programa",t:"program"},{k:"status",l:"Estado",t:"select",o:["Primer contacto","En charla","Propuesta enviada","Cerrado","Perdido"]},
    {k:"gives",l:"Qué aporta",t:"select",o:["Dinero","Productos o servicios","Dinero y productos"],full:1},
    {k:"value",l:"Monto de cada pago",t:"number"},{k:"currency",l:"Moneda",t:"select",o:["ARS","USD"]},
    {k:"freq",l:"Cuándo paga",t:"select",o:["Pago único","Todos los meses"]},{k:"method",l:"Cómo paga",t:"text"},
    {k:"start",l:"Primer pago",t:"date"},{k:"end",l:"Termina el acuerdo",t:"date"},
    {k:"products",l:"Qué productos o servicios da",t:"textarea",full:1},
    {k:"counter",l:"Qué recibe a cambio",t:"textarea",full:1},
    {k:"level",l:"Nivel o forma de entrar",t:"text"},{k:"owner",l:"Responsable",t:"text"},
    {k:"next",l:"Próximo paso",t:"text"},{k:"date",l:"Último contacto",t:"date"},
    {k:"notes",l:"Notas",t:"textarea",full:1}]},
  deliveries:{one:"entrega",fields:[
    {k:"what",l:"Producto o servicio",t:"text",req:1,full:1},
    {k:"sponsor",l:"Sponsor",t:"sponsor",req:1},{k:"qty",l:"Cantidad",t:"number"},
    {k:"date",l:"Fecha de entrega",t:"date",req:1},{k:"status",l:"Estado",t:"select",o:["Pendiente","Recibido"]},
    {k:"amount",l:"Valor estimado total ($)",t:"number"},{k:"place",l:"Dónde está o quién lo tiene",t:"text"},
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
const DEFAULTS={invoices:()=>({date:iso(new Date()),currency:"ARS",status:"A facturar"}),events:()=>({type:"alquiler",repeat:"no",date:iso(new Date()),start:"18:00",end:"20:00"}),shifts:()=>({date:iso(new Date()),start:"18:00",end:"20:00",rateType:"Por hora",status:"Pendiente"}),budgets:()=>({kind:"Costo",month:S.month,repeat:"no",status:"Estimado"}),projects:()=>({vertical:"Nexo Studios",kind:"Podcast",stage:"Dirección General",mode:"tecnica",hours:2,budgetStatus:"Sin presupuesto",checklist:{}}),deliveries:()=>({date:iso(new Date()),status:"Pendiente",qty:1}),sponsors:()=>({status:"Primer contacto",currency:"ARS",gives:"Dinero",freq:"Todos los meses",date:iso(new Date())}),ads:()=>({currency:"ARS",status:"Planificada"}),expenses:()=>({date:iso(new Date()),currency:"ARS",status:"Pendiente"}),programs:()=>({status:"En proyección",freq:"Semanal",_unit:"hora",bg:"#001A70",accent:"#F01010",crew:[]}),equipment:()=>({status:"Sin revisar",qty:1}),staff:()=>({kind:"Freelance"})};
// programs_off guarda los programas en pausa o archivados, y programs_notes las notas internas: solo dirección los lee
const ADMIN_COLS=["programs_off","programs_notes","programs_rates","invoices","moves","deliveries","events","shifts","budgets","projects","sponsors","ads","expenses","equipment","staff"];

// ---------- estado ----------
const S={db:null,user:null,dbState:"loading",data:{},loaded:{},canEdit:null,rates:null,me:null,tab:"home",filter:{},q:"",week:mondayOf(new Date()),month:iso(new Date()).slice(0,7),seg:"programas",day:iso(new Date()),rep:{per:"mes",kind:"general",day:iso(new Date())},form:null,restore:null};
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
function stClass(s){return({"Cobrada":"st-ok","Recibido":"st-ok","Facturada":"st-warn","Pagado":"st-ok","Pagada":"st-ok","Operativo":"st-ok","Activa":"st-ok","Al aire":"st-ok","Aprobado":"st-ok","Seña cobrada":"st-ok","Cerrado":"st-ok","En proyección":"st-info","Pendiente":"st-warn","En reparación":"st-warn","Pausada":"st-warn","Prestado":"st-warn","Para aprobar":"st-warn","En pausa":"st-warn","Propuesta enviada":"st-warn","Falta":"st-bad","Perdido":"st-bad"})[s]||"st-mute"}
const boss=()=>!!S.me&&S.me.profile==="direccion";
function rates(){return Object.assign({hourTech:0,hourFull:0,minHours:2,deposit:50,validity:15},S.rates||{})}
function budget(p){const r=rates(),q=Number(p.hours||0),h=q?Math.max(r.minHours,q):0,rate=p.mode==="completa"?r.hourFull:r.hourTech,base=h*rate,ex=Number(p.extras||0),total=base+ex;return{h,rate,base,ex,total,dep:Math.round(total*r.deposit/100),r}}
function checkCount(p){const c=p.checklist||{};return CHECK.filter(([k])=>c[k]).length}
function shiftCalc(s){const h=s.start&&s.end?(endMins(s)-mins(s.start))/60:0,r=Number(s.rate||0);return{h,amount:s.rateType==="Por hora"?Math.round(h*r):s.rateType==="Por jornada"?r:0}}

// ---------- programas ----------
const allPrograms=()=>[...S.data.programs,...S.data.programs_off].sort((a,b)=>(a.order||99)-(b.order||99)||String(a.name).localeCompare(b.name));
const program=id=>S.data.programs.find(p=>p.id===id)||S.data.programs_off.find(p=>p.id===id);
const pName=id=>{const p=id&&program(id);return p?p.name:""};
const sponsorName=id=>{const x=id&&S.data.sponsors.find(s=>s.id===id);return x?x.brand:""};
const payer=x=>[pName(x.program),sponsorName(x.sponsor)].filter(Boolean).join(" · ")||x.client||x.concept;
const staffName=id=>{const p=S.data.staff.find(x=>x.id===id);return p?p.name:""};
const hex6=(v,d)=>/^#[0-9a-f]{6}$/i.test(v||"")?v:d;
function ink(bg){const n=parseInt(bg.slice(1),16);return(0.299*(n>>16)+0.587*((n>>8)&255)+0.114*(n&255))>150?"#0F1626":"#FFFFFF"}
function brand(p){const b=hex6(p.bg,"#001A70");return`--pb:${b};--pi:${ink(b)};--pa:${hex6(p.accent,"#F01010")}`}
function logoSrc(p){if(/^data:image\/(webp|png|jpeg);base64,[A-Za-z0-9+/=]+$/.test(p.logo||""))return p.logo;return Object.prototype.hasOwnProperty.call(IMG,p.logoKey)?IMG[p.logoKey]:""}
function mark(p){const s=logoSrc(p);return`<div class="mark">${s?`<img src="${s}" alt="${esc(p.name)}">`:`<div class="word">${esc(p.name)}</div>`}</div>`}
function when(p){
  const d=p.day!==""&&p.day!=null?DAYS[p.day]:"";if(p.freq==="Fechas puntuales"){const n=(p.dates||[]).filter(x=>x.date>=iso(new Date())).sort((a,b)=>a.date.localeCompare(b.date))[0];return n?"Próxima: "+nice(n.date):"Fechas a confirmar"}
  if(!d)return p.launch?"Desde "+p.launch:"Día a confirmar";
  return d+(p.start?" "+span(p):", horario a confirmar")+({Quincenal:" · cada 15 días",Mensual:" · una vez por mes"}[p.freq]||"")+(p.from>iso(new Date())?" · desde el "+nice(p.from):"");
}
const socials=p=>[["Instagram",p.ig,"https://www.instagram.com/"],["TikTok",p.tt,"https://www.tiktok.com/@"],["YouTube",p.yt,"https://www.youtube.com/@"],["Otra",p.web,""]].filter(x=>x[1]);
function socialLink([n,v,base]){const u=/^https?:\/\//i.test(v)?v:/^[\w-]+(\.[\w-]+)+(\/|$)/.test(v)&&(n==="Otra"||v.includes("/"))?"https://"+v:base&&/^@?[\w.-]+$/.test(v)?base+v.replace(/^@/,""):"";return u?`<a href="${esc(u)}" target="_blank" rel="noopener noreferrer">${esc(n==="Otra"?v:n+" "+v)}</a>`:`<span>${esc(n==="Otra"?v:n+" "+v)}</span>`}
const lacks=p=>[!logoSrc(p)&&"logo",!socials(p).length&&"redes",(p.freq!=="Fechas puntuales"&&(!p.start||!p.end))&&"horario",!(p.crew||[]).length&&"equipo",!isFree(p.id)&&!feeOf(p.id,iso(new Date()).slice(0,7))&&"costo del servicio",!costOf(p.id,iso(new Date()).slice(0,7))&&"costo operativo",!prodOf(p.id,iso(new Date()).slice(0,7))&&"producción"].filter(Boolean);

// Horario del programa en una fecha, o null si no sale. Mandan las fechas asignadas a mano (dates); si no hay, la frecuencia.
// Cuenta si está al aire, si está en proyección con primera emisión cargada, o si ya se dio de baja pero todavía salía (to = última fecha).
function slotOn(p,key){
  const live=p.status==="Al aire",soon=p.status==="En proyección";if(!live&&!soon&&!p.to||p.to&&key>p.to&&!live)return null;
  const own=(p.dates||[]).find(x=>x.date===key);if(own)return{start:own.start||p.start||"",end:own.end||p.end||""};
  const d=parse(key);if(p.freq==="Fechas puntuales"||p.day===""||p.day==null||Number(p.day)!==d.getDay()||p.from&&key<p.from||soon&&!p.from)return null;
  if(p.from&&p.freq==="Quincenal"){const f=parse(p.from),a=addDays(f,(Number(p.day)-f.getDay()+7)%7);if(Math.round((d-a)/6048e5)%2)return null}
  if(p.from&&p.freq==="Mensual"){const f=parse(p.from),a=addDays(f,(Number(p.day)-f.getDay()+7)%7),n=x=>Math.ceil(x.getDate()/7),last=addDays(d,7).getMonth()!==d.getMonth();if(n(a)===5?!last:n(d)!==n(a))return null}
  return{start:p.start||"",end:p.end||""};
}
function emissions(p,a,b){const o=[];for(let d=parse(a);iso(d)<=b;d=addDays(d,1)){const k=iso(d),s=slotOn(p,k);if(s&&s.start&&s.end&&!(p.skip||[]).includes(k))o.push({k,h:(endMins(s)-mins(s.start))/60})}return o}
const monthEnd=ym=>iso(addDays(parse(shiftMonth(ym,1)+"-01"),-1));
function eventsOn(day){
  const key=iso(day),wd=day.getDay();
  const prog=[...S.data.programs,...S.data.programs_off].map(p=>[p,slotOn(p,key)]).filter(x=>x[1]).map(([p,s])=>({_c:"air",id:p.id,title:p.name,type:"programa",start:s.start,end:s.end,off:(p.skip||[]).includes(key),key}));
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
  if(!boss())S.tab="grid";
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
  switch(S.tab){case"home":return viewHome();case"events":return viewCalendar();case"programs":return viewPrograms();case"shifts":return viewShifts();case"fees":return viewFees();case"audit":return viewAudit();case"reports":return viewReports();case"grid":return viewGrid();case"budgets":return viewBudgets();default:return viewList(S.tab)}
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
function login(m){S.me=m;if(!WEB)saveSession(m._c+"/"+m.id);S.tab=boss()?"home":"grid";if(boss())subscribeAdmin();else sub("events");render();window.scrollTo(0,0)}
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
  const miss=S.data.programs.filter(p=>p.status==="Al aire"&&lacks(p).length);
  return `<div class="hello"><h1>Hola, ${esc(S.me.name.split(" ")[0])}</h1><div class="roles"><span class="role">${esc(S.me.title||"Dirección")}</span></div><div class="actions" style="margin-top:12px"><button class="btn" data-tab="reports">Reportes</button><button class="btn ghost" data-tab="invoices">Facturación</button></div></div>
  ${piso()}<div class="stats">${st.map(([v,l,t,a])=>`<button class="panel" data-tab="${t}" style="text-align:left;cursor:pointer"><div class="stat ${a?"alert":""}">${esc(v)}<small>${esc(l)}</small></div></button>`).join("")}</div>
  <div class="grid two"><div class="panel"><h3>Lo que viene</h3>${next.length?`<div class="list">${next.map(([d,e])=>`<button class="row" data-ev="${e._c}:${esc(e.id)}:${iso(d)}"><div class="main"><div class="t">${esc(e.title)}</div><div class="s">${DAYS[d.getDay()]} ${d.getDate()} · ${e.start?esc(span(e)):"horario a confirmar"}</div></div></button>`).join("")}</div>`:`<div class="emptybox">Nada en las próximas dos semanas.</div>`}</div>
  <div class="panel"><h3>Para resolver</h3><div class="list">${[...appr.map(p=>`<button class="row" data-open="projects:${esc(p.id)}"><div class="main"><div class="t">${esc(p.title)}</div><div class="s">Presupuesto para aprobar</div></div><div class="r">${money(budget(p).total,"ARS")}</div></button>`),...apprB.map(b=>`<button class="row" data-open="budgets:${esc(b.id)}"><div class="main"><div class="t">${esc(b.concept)}</div><div class="s">${esc(pName(b.program))} · partida para aprobar</div></div><div class="r">${money(b.amount,"ARS")}</div></button>`),...miss.map(p=>`<button class="row" data-open="programs:${esc(p.id)}"><div class="main"><div class="t">${esc(p.name)}</div><div class="s">Falta cargar: ${lacks(p).join(", ")}</div></div></button>`)].join("")||'<div class="emptybox">Todo al día.</div>'}</div></div></div>`;
}

// ---------- agenda ----------
function viewCalendar(){
  const w=S.week,end=addDays(w,6),tk=iso(new Date()),af=S.filter.events||"";
  let days="";
  for(let i=0;i<7;i++){const d=addDays(w,i),k=iso(d);let evs=eventsOn(d);if(af)evs=evs.filter(e=>e.type===af);
    days+=`<div class="day ${k===tk?"today":""}"><h3>${DAYS[d.getDay()]} ${d.getDate()}${k===tk?" · hoy":""}</h3>${evs.length?evs.map(e=>`<button class="ev ${e.start?"":"tbc"}" style="--c:${evColor(e)}${e.off?";opacity:.5":""}" data-ev="${e._c}:${esc(e.id)}:${k}"><span class="h">${e.start?esc(e.start)+(e.end?"–"+esc(e.end):""):"A confirmar"}</span><span><b>${esc(e.title)}</b><br><span class="s">${e.off?"No sale este día":esc(EV_TYPES[e.type]||"")+(e.who?" · "+esc(e.who):"")}</span>${e.clash?'<br><span class="clash">Se pisa con otro horario</span>':""}</span></button>`).join(""):`<div class="none">Libre</div>`}</div>`}
  return `<div class="head"><h1>Agenda</h1><button class="btn ghost" data-new="programs">Agregar programa</button><button class="btn" data-new="events">Agregar evento</button></div>
  <div class="chips">${[["","Todo"],...Object.entries(EV_TYPES)].map(([k,l])=>`<button class="chip" data-filter="events" data-val="${k}" aria-pressed="${af===k}">${l}</button>`).join("")}</div>
  <div class="weeknav"><button class="iconbtn" data-week="-1" aria-label="Semana anterior">‹</button><div class="lbl">${w.getDate()}${w.getMonth()!==end.getMonth()?" de "+MONTHS[w.getMonth()]:""} al ${end.getDate()} de ${MONTHS[end.getMonth()]}</div><button class="btn ghost" data-week="0">Hoy</button><button class="iconbtn" data-week="1" aria-label="Semana siguiente">›</button></div>
  <div class="week">${days}</div><p class="ro" style="margin-top:8px">Los programas al aire salen solos según su día y horario. Los proyectos de clientes, según su fecha de grabación.</p>`;
}
function openAir(id,key){
  const p0=program(id);if(!p0)return;const p=Object.assign({},p0,slotOn(p0,key)||{}),off=(p.skip||[]).includes(key),crew=p.crew||[],d=parse(key);
  const done=crew.filter(c=>S.data.shifts.some(s=>s.program===id&&s.date===key&&s.person===c.id));
  const sh=openSheet(`<div class="hero" style="${brand(p)}">${mark(p)}</div><h2>${esc(p.name)}</h2><p class="ro" style="margin-top:-6px">${DAYS[d.getDay()]} ${nice(key)} · ${p.start?esc(span(p)):"horario a confirmar"}${off?" · no sale este día":""}</p>
   <div class="panel"><h3>Jornadas del equipo</h3>${crew.length?`<div class="crew">${crew.map(c=>`<span>${esc(staffName(c.id)||c.name)}${done.includes(c)?" ✓":""}</span>`).join("")}</div>${p.start&&p.end?`<p class="ro" style="margin:10px 0 0">${done.length===crew.length?"Ya están cargadas las horas de todos.":"Carga una jornada de "+hrs((endMins(p)-mins(p.start))/60)+" para cada uno, con el valor de su ficha. Después podés ajustar cada una."}</p>`:'<p class="ro" style="margin:10px 0 0">Cargá el horario del programa para poder registrar las horas.</p>'}`:'<p class="ro" style="margin:0">Este programa no tiene equipo asignado.</p>'}</div>
   <div class="actions"><button class="btn ghost" id="skip">${off?"Volver a programarlo":"No sale este día"}</button><button class="btn ghost" id="dates">Cambiar horario o fecha</button><button class="btn ghost" id="prog">Ver programa</button><div class="grow"></div>${crew.length>done.length&&p.start&&p.end&&!off?'<button class="btn" id="mk">Cargar horas del equipo</button>':""}</div>`);
  sh.querySelector("#prog").onclick=()=>openProgram(p0);sh.querySelector("#dates").onclick=()=>openDates(p0,key.slice(0,7));
  sh.querySelector("#skip").onclick=async e=>{e.target.disabled=true;try{await S.db.collection(S.data.programs.some(x=>x.id===id)?"programs":"programs_off").doc(id).update({skip:off?p.skip.filter(x=>x!==key):[...(p.skip||[]),key]});closeSheet();toast(off?"Programado de nuevo":"Marcado: no sale ese día")}catch(x){e.target.disabled=false;fail(x)}};
  const mk=sh.querySelector("#mk");if(mk)mk.onclick=async()=>{mk.disabled=true;let n=0;try{for(const c of crew.filter(c=>!done.includes(c))){const s=S.data.staff.find(x=>x.id===c.id)||{};await S.db.collection("shifts").doc(`${id}_${key}_${c.id}`).set({person:c.id,date:key,program:id,task:c.role||s.role||"",start:p.start,end:p.end,rateType:s.rateType||"Por hora",rate:s.rate==null?null:s.rate,status:"Pendiente",paidAt:"",notes:"",createdAt:Date.now(),createdBy:S.me.name});n++}closeSheet();toast(n===1?"1 jornada cargada":n+" jornadas cargadas")}catch(x){mk.disabled=false;fail(x)}};
}

// ---------- programas (vista) ----------
function viewPrograms(){
  const list=allPrograms();
  const card=p=>`<button class="prog" style="${brand(p)}" data-open="programs:${esc(p.id)}">${mark(p)}<div class="pi"><b>${esc(p.name)}</b><span>${esc(when(p))}</span></div></button>`;
  const sub={"Al aire":"En emisión","En proyección":"En desarrollo, a partir de 2027"};
  return `<div class="head"><h1>Programas</h1><button class="btn" data-new="programs">Agregar programa</button></div>
  ${P_ST.map(st=>{const x=list.filter(p=>p.status===st);return x.length?`<h2 class="sec">${st}<small>${sub[st]||""}</small></h2><div class="progs">${x.map(card).join("")}</div>`:""}).join("")||'<div class="emptybox">Todavía no hay programas cargados.</div>'}`;
}
function openProgram(p){
  const f=[["Estado",p.status],["Frecuencia",p.freq||"Semanal"],["Día y horario",when(p)],["Horas por programa",p.start&&p.end?hrs((endMins(p)-mins(p.start))/60):p.hours?hrs(p.hours):""],["Lanzamiento",p.day?"":p.launch],["Modalidad",p.model],["Cliente o coproductor",p.partner],["Contacto",p.contact],["Acuerdo",p.share],["Dónde sale",p.platform]].filter(x=>x[1]),so=socials(p);
  let extra="";
  {
    const m=finance(p.id,S.month),n=(S.data.programs_notes.find(x=>x.id===p.id)||{}).text;
    const sp=S.data.sponsors.filter(s=>s.program===p.id&&s.status!=="Perdido");
    extra=`<div class="panel"><h3>Números de ${monthName(S.month)}</h3><table class="money"><tr><th></th><th>Presupuestado</th><th>Real</th></tr><tr><td>Ingresos</td><td>${money(m.inc,"ARS")}</td><td>—</td></tr><tr><td>Costos</td><td>${money(m.cost,"ARS")}</td><td>${money(m.real,"ARS")}</td></tr></table><p class="ro" style="margin:10px 0 0">${m.rate?`Paga ${money(m.rate,"ARS")} ${unitText(feeRow(p.id,S.month).unit)}: ${hrs(m.airH)} de aire en el mes son ${money(m.air,"ARS")}. `:isFree(p.id)?"Se acordó no cobrarle las horas. ":"Todavía no tiene costo del servicio. "}${costOf(p.id,S.month)?`Costo operativo: ${money(costOf(p.id,S.month),"ARS")} por mes. `:""}${prodOf(p.id,S.month)?`Producción: ${money(prodOf(p.id,S.month),"ARS")} por mes. `:""}El equipo lleva ${hrs(m.h)} trabajadas.</p><div class="actions"><button class="btn ghost" id="fee">Cargar o cambiar importes</button></div></div>
    ${sp.length?`<div class="panel"><h3>Sponsors</h3><div class="crew">${sp.map(s=>`<span>${esc(s.brand)} · ${esc(s.status)}</span>`).join("")}</div></div>`:""}${n?`<div class="panel"><h3>Notas internas</h3><div style="white-space:pre-line">${esc(n)}</div></div>`:""}`;
  }
  const crew=p.crew||[];
  const sh=openSheet(`<div class="hero" style="${brand(p)}">${mark(p)}</div><h2>${esc(p.name)}</h2>
   <dl class="facts">${p.format?`<div class="full"><dd style="font-weight:400">${esc(p.format)}</dd></div>`:""}${f.map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join("")}</dl>
   ${so.length?`<div class="crew" style="margin:0 0 14px">${so.map(socialLink).join("")}</div>`:""}<div class="actions" style="margin:0 0 14px"><button class="btn ghost" id="dates">Fechas y horarios</button></div>
   <div class="panel"><h3>Equipo técnico</h3>${crew.length?`<div class="crew">${crew.map(c=>`<span>${esc(staffName(c.id)||c.name)}</span>`).join("")}</div>`:'<p class="ro" style="margin:0">Sin equipo asignado.</p>'}<div class="actions"><button class="btn ghost" id="team">Cambiar equipo</button></div></div>${extra}
   <div class="actions">${p.status==="Al aire"?'<button class="btn danger" id="baja">Dar de baja</button>':'<button class="btn ghost" id="alta">Dar de alta</button>'}<div class="grow"></div><button class="btn ghost" id="x">Cerrar</button>${boss()?'<button class="btn" id="ed">Editar y asignar equipo</button>':""}</div>`);
  sh.querySelector("#dates").onclick=()=>openDates(p,S.month);sh.querySelector("#team").onclick=()=>openCrew(p);const fe=sh.querySelector("#fee");if(fe)fe.onclick=()=>openFee(p);
  const mv=sh.querySelector("#baja,#alta");if(mv)mv.onclick=()=>openMove(p,mv.id==="alta"?"Alta":"Baja");
  sh.querySelector("#x").onclick=closeSheet;const ed=sh.querySelector("#ed");if(ed)ed.onclick=()=>openForm("programs",p);
}

// ---------- equipo de un programa ----------
function openCrew(p){
  const on=(p.crew||[]).map(c=>c.id),L=S.data.staff.filter(s=>s.kind!=="Inversor").sort((a,b)=>on.includes(b.id)-on.includes(a.id)||LIST.staff.sort(a,b));
  const sh=openSheet(`<h2>${esc(p.name)}: equipo</h2><form class="form"><fieldset class="full"><legend>Quiénes trabajan en este programa</legend>${L.map(s=>`<label class="ck"><input type="checkbox" name="crew" value="${esc(s.id)}" ${on.includes(s.id)?"checked":""}>${esc(s.name)}${s.role?" · "+esc(s.role):""}</label>`).join("")}</fieldset>
   <label for="cn">Sumar a alguien nuevo<input id="cn" placeholder="Nombre"></label><label for="cr">Tarea<input id="cr" placeholder="Ej.: sonido"></label></form><p class="ro" style="margin:10px 0 0">Cambia solo este programa. Las jornadas ya cargadas no se tocan.</p>
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar equipo</button></div>`);
  S.form={collect:()=>null};sh.querySelector("form").onsubmit=e=>e.preventDefault();sh.querySelector("#x").onclick=closeSheet;
  sh.querySelector("#ok").onclick=async e=>{
    const name=$("cn").value.trim(),by={updatedBy:S.me.name,updatedAt:Date.now()},crew=[...sh.querySelectorAll("[name=crew]:checked")].map(i=>({id:i.value,name:staffName(i.value)}));
    if(name&&S.data.staff.some(s=>norm(s.name)===norm(name)))return toast(name+" ya está en la lista: marcalo ahí");
    e.target.disabled=true;
    try{
      if(name){const id=S.db.collection("staff").doc().id;await S.db.collection("staff").doc(id).set({name,role:$("cr").value.trim(),area:"Técnica",kind:"Freelance",order:30,createdAt:Date.now(),createdBy:S.me.name,...by});crew.push({id,name})}
      await S.db.collection(S.data.programs.some(x=>x.id===p.id)?"programs":"programs_off").doc(p.id).update({crew,...by});closeSheet();toast("Equipo guardado");
    }catch(x){e.target.disabled=false;fail(x)}};
}

// ---------- fechas y horarios de un programa ----------
// Un cambio de horario o una fecha extra se guarda en dates; una que no sale, en skip. La frecuencia no se toca.
function openDates(p,ym,draft){
  const D=draft||{dates:[...(p.dates||[])],skip:[...(p.skip||[])],dirty:0},v=Object.assign({},p,{dates:D.dates}),reg=k=>slotOn(Object.assign({},p,{dates:[]}),k),L=[];
  for(let d=parse(ym+"-01");iso(d).slice(0,7)===ym;d=addDays(d,1)){const k=iso(d),s=slotOn(v,k);if(s)L.push([k,s])}
  const clash=(k,s)=>s.start&&!D.skip.includes(k)?eventsOn(parse(k)).filter(e=>e.start&&!e.off&&e.type!=="reunion"&&!(e._c==="air"&&e.id===p.id)&&mins(e.start)<endMins(s)&&mins(s.start)<endMins(e)).map(e=>e.title):[];
  const can=["Al aire","En proyección"].includes(p.status);
  const sh=openSheet(`<h2>${esc(p.name)}: fechas</h2><p class="ro" style="margin:-6px 0 12px">${esc((p.freq||"Semanal")+" · "+when(p))}</p>
   <div class="weeknav"><button class="iconbtn" data-dm="-1" aria-label="Mes anterior">‹</button><div class="lbl">${monthName(ym)}</div><button class="iconbtn" data-dm="1" aria-label="Mes siguiente">›</button></div>
   ${L.map(([k,s])=>{const off=D.skip.includes(k),c=clash(k,s);return `<div class="dt ${off?"off":""}"><b>${DAYS[parse(k).getDay()]} ${parse(k).getDate()}</b><input type="time" aria-label="Desde" data-k="${k}" data-f="start" value="${esc(s.start)}" ${off?"disabled":""}><input type="time" aria-label="Hasta" data-k="${k}" data-f="end" value="${esc(s.end)}" ${off?"disabled":""}><button class="btn ghost" data-tg="${k}">${!reg(k)?"Quitar":off?"Sí sale":"No sale"}</button>${off?'<small class="st-mute">No sale este día</small>':c.length?`<small class="clash">Se pisa con ${esc(c.join(", "))}</small>`:""}</div>`}).join("")||`<div class="emptybox">Sin fechas en ${monthName(ym)}.</div>`}
   ${can?`<div class="panel" style="margin-top:14px"><h3>Agregar una fecha</h3><div class="dt"><input type="date" id="nd" aria-label="Fecha" value="${ym}-01"><input type="time" id="ns" aria-label="Desde" value="${esc(p.start||"")}"><input type="time" id="ne" aria-label="Hasta" value="${esc(p.end||"")}"><button class="btn ghost" id="na">Agregar</button></div></div>`:""}
   <p class="ro" style="margin:10px 0 0">Para cambiar el día fijo, el horario habitual o la frecuencia, editá el programa.</p>
   <div class="actions"><button class="btn ghost" id="ed">Editar programa</button><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar fechas</button></div>`);
  if(D.dirty)S.form={collect:()=>null};
  const again=m=>openDates(p,m||ym,D),put=(k,s)=>{const r=reg(k);D.dates=D.dates.filter(x=>x.date!==k);if(!r||r.start!==s.start||r.end!==s.end)D.dates.push({date:k,start:s.start,end:s.end});D.dates.sort((a,b)=>a.date.localeCompare(b.date));D.dirty=1};
  sh.querySelectorAll("[data-dm]").forEach(b=>b.onclick=()=>again(shiftMonth(ym,+b.dataset.dm)));
  sh.querySelectorAll("[data-tg]").forEach(b=>b.onclick=()=>{const k=b.dataset.tg;if(!reg(k)){D.dates=D.dates.filter(x=>x.date!==k);D.skip=D.skip.filter(x=>x!==k)}else D.skip=D.skip.includes(k)?D.skip.filter(x=>x!==k):[...D.skip,k].sort();D.dirty=1;again()});
  sh.querySelectorAll("[data-k]").forEach(i=>i.onchange=()=>{const k=i.dataset.k,g=f=>sh.querySelector(`[data-k="${k}"][data-f="${f}"]`).value;put(k,{start:g("start"),end:g("end")});S.form={collect:()=>null}});
  const na=sh.querySelector("#na");if(na)na.onclick=()=>{const k=$("nd").value,s={start:$("ns").value,end:$("ne").value};if(!k||!s.start||!s.end||s.start===s.end)return toast("Completá la fecha y el horario");D.skip=D.skip.filter(x=>x!==k);put(k,s);again(k.slice(0,7))};
  sh.querySelector("#x").onclick=closeSheet;sh.querySelector("#ed").onclick=()=>openForm("programs",p);
  sh.querySelector("#ok").onclick=async e=>{if(D.dates.some(x=>!x.start||!x.end||x.start===x.end))return toast("Hay una fecha con el horario incompleto");e.target.disabled=true;try{await S.db.collection(S.data.programs.some(x=>x.id===p.id)?"programs":"programs_off").doc(p.id).update({dates:D.dates,skip:D.skip,updatedAt:Date.now(),updatedBy:S.me.name});closeSheet();toast("Fechas guardadas")}catch(x){e.target.disabled=false;fail(x)}};
}
// Mes desde el que rige lo que se carga en la ficha: el actual, o el de la primera emisión si es más adelante
const feeMonth=p=>{const m=iso(new Date()).slice(0,7);return p.from&&p.from.slice(0,7)>m?p.from.slice(0,7):m};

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
  const rate=feeOf(pid,ym),p=program(pid),A=p?airing(p,ym+"-01",monthEnd(ym)):{n:0,h:0,v:0},airH=A.h,air=Math.round(A.v),op=A.n?costOf(pid,ym)+prodOf(pid,ym):0;
  return{B,op,rate,airH,air,inc:air+sum(B.filter(b=>b.kind==="Ingreso"),b=>b.amount),cost:op+sum(B.filter(b=>b.kind!=="Ingreso"),b=>b.amount),real:sum(sh,s=>shiftCalc(s).amount)+sum(ex,x=>x.amount),h:sum(sh,s=>shiftCalc(s).h)};
}
function viewBudgets(){
  const seg=`<div class="seg">${[["programas","Programas"],["clientes","Clientes"]].map(([k,l])=>`<button class="chip" data-seg="${k}" aria-pressed="${S.seg===k}">${l}</button>`).join("")}</div>`;
  if(S.seg==="clientes"){
    const P=[...S.data.projects].filter(p=>p.stage!=="Cerrado"||p.budgetStatus!=="Pagado").sort((a,b)=>BUDGET_ST.indexOf(a.budgetStatus)-BUDGET_ST.indexOf(b.budgetStatus));
    return `<div class="head"><h1>Presupuestos</h1><button class="btn" data-new="projects">Nuevo presupuesto</button></div>${seg}${P.length?`<div class="list">${P.map(p=>`<button class="row" data-open="projects:${esc(p.id)}"><div class="main"><div class="t">${esc(p.title)}</div><div class="s">${esc([p.client,p.vertical].filter(Boolean).join(" · "))}</div></div><div class="r">${money(budget(p).total,"ARS")}<small class="${stClass(p.budgetStatus)}">${esc(p.budgetStatus)}</small></div></button>`).join("")}</div>`:'<div class="emptybox">Todavía no hay presupuestos de clientes.</div>'}<div class="actions"><button class="btn ghost" id="ratesBtn">Tarifas de estudio</button></div>`;
  }
  const rows=allPrograms().map(p=>[p,finance(p.id,S.month)]).filter(([p,m])=>p.status==="Al aire"||m.B.length||m.real),T=k=>sum(rows,r=>r[1][k]),items=rows.flatMap(([p,m])=>m.B);
  return `<div class="head"><h1>Presupuestos</h1><button class="btn" data-new="budgets">Agregar partida</button></div>${seg}${monthNav()}
  <div class="panel"><div class="scroll"><table class="money"><tr><th>Programa</th><th>Ingresos</th><th>Costo previsto</th><th>Costo real</th><th>Resultado</th></tr>${rows.map(([p,m])=>`<tr><td>${esc(p.name)}</td><td>${money(m.inc,"ARS")}</td><td>${money(m.cost,"ARS")}</td><td class="${m.cost&&m.real>m.cost?"st-bad":""}">${money(m.real,"ARS")}</td><td>${money(m.inc-m.real,"ARS")}</td></tr>`).join("")}<tr class="tot"><td>Total</td><td>${money(T("inc"),"ARS")}</td><td>${money(T("cost"),"ARS")}</td><td>${money(T("real"),"ARS")}</td><td>${money(T("inc")-T("real"),"ARS")}</td></tr></table></div><p class="ro" style="margin:10px 0 0">El costo real suma las jornadas y los gastos en pesos asignados a cada programa. Los ingresos suman lo que vale el servicio de cada programa en el mes y las partidas de ingreso. El costo previsto suma su costo operativo, su producción y las partidas de costo. Resultado: ingresos previstos menos costo real.</p></div>
  <h2 class="sec">Partidas</h2>${items.length?`<div class="list">${items.map(b=>`<button class="row" data-open="budgets:${esc(b.id)}"><div class="main"><div class="t">${esc(b.concept)}</div><div class="s">${esc(pName(b.program))} · ${esc(b.kind)}${b.repeat==="mensual"?" · todos los meses":""}</div></div><div class="r">${money(b.amount,"ARS")}<small class="${stClass(b.status)}">${esc(b.status)}</small></div></button>`).join("")}</div>`:`<div class="emptybox">Sin partidas en ${monthName(S.month)}.</div>`}`;
}
function openRates(){
  const r=rates(),F=[["hourTech","Hora técnica ($)"],["hourFull","Hora completa, con producción ($)"],["minHours","Jornada mínima (h)"],["deposit","Seña (%)"],["validity","Validez (días)"]];
  const sh=openSheet(`<h2>Tarifas de estudio</h2><form class="form" id="rf">${F.map(([k,l])=>`<label class="full" for="r_${k}">${l}<input id="r_${k}" type="number" inputmode="decimal" min="0" step="any" value="${esc(r[k])}"></label>`).join("")}</form><p class="ro" style="margin:10px 0 0">Al cambiarlas se recalculan todos los presupuestos de clientes por hora.</p><div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar tarifas</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;
  sh.querySelector("#ok").onclick=async e=>{e.target.disabled=true;const d={};F.forEach(([k])=>d[k]=Number(sh.querySelector("#r_"+k).value||0));try{await S.db.doc("config/rates").set(d);closeSheet();toast("Tarifas guardadas")}catch(x){e.target.disabled=false;fail(x)}};
}

// ---------- pagos y tarifas ----------
// programs_rates/{programa} = {list:[{from:"2027-01",rate,unit}],costs:[{from,rate}],prods:[{from,rate}],free,note}: servicio, costo operativo y producción. Cada valor rige desde su mes, así un cambio no toca los meses anteriores.
const feeDoc=id=>S.data.programs_rates.find(x=>x.id===id)||{};
const inForce=(l,ym)=>(l||[]).filter(x=>x.from<=ym).sort((a,b)=>b.from.localeCompare(a.from))[0];
function feeRow(id,ym){const d=feeDoc(id),x=!d.free&&inForce(d.list,ym);return x&&Number(x.rate)?{rate:Number(x.rate),unit:x.unit||"hora"}:null}
const feeOf=(id,ym)=>(feeRow(id,ym)||{rate:0}).rate;
const costOf=(id,ym)=>Number((inForce(feeDoc(id).costs,ym)||{}).rate||0);
const prodOf=(id,ym)=>Number((inForce(feeDoc(id).prods,ym)||{}).rate||0);
const unitText=u=>(UNIT[u||"hora"]||UNIT.hora).toLowerCase();
function airing(p,a,b){
  const o={n:0,h:0,v:0},per={};
  for(const {k,h} of emissions(p,a,b)){const ym=k.slice(0,7),f=feeRow(p.id,ym);o.n++;o.h+=h;
    // El abono mensual se reparte entre las emisiones del mes, para que sirva también en un reporte diario o semanal
    o.v+=!f?0:f.unit==="mes"?f.rate/(per[ym]||(per[ym]=emissions(p,ym+"-01",monthEnd(ym)).length)):f.unit==="emision"?f.rate:h*f.rate}
  return o;
}
function airHours(id,ym){
  const p=program(id);return p?airing(p,ym+"-01",monthEnd(ym)).h:0;
}
const isFree=id=>!!feeDoc(id).free; // se acordó no cobrarle: no es lo mismo que "falta el valor"
const payText=s=>s.rateType==="Sin cargo"?"Sin cargo":s.rate?money(s.rate,"ARS"):"Sin valor";
function viewFees(){
  const crew=new Set(allPrograms().filter(p=>P_VIS.includes(p.status)).flatMap(p=>(p.crew||[]).map(c=>c.id))),team=S.data.staff.filter(s=>s.kind!=="Inversor").sort(LIST.staff.sort);
  const person=s=>`<button class="row" data-wage="${esc(s.id)}"><div class="main"><div class="t">${esc(s.name)}</div><div class="s">${esc(s.role||"")}</div></div><div class="r">${esc(payText(s))}${s.rate&&s.rateType!=="Sin cargo"?`<small class="st-mute">${esc((s.rateType||"Por hora").toLowerCase())}</small>`:""}</div></button>`;
  const A=team.filter(s=>crew.has(s.id)),B=team.filter(s=>!crew.has(s.id));
  return `<div class="head"><h1>Pagos y tarifas</h1><button class="btn" data-new="staff">Agregar persona</button></div>
  <p class="ro">Tocá una persona o un programa para cargar sus importes.</p>
  <h2 class="sec" style="margin-top:6px">Lo que se le paga a cada técnico</h2><div class="list">${A.map(person).join("")||'<div class="emptybox">Ningún programa tiene equipo asignado.</div>'}</div>
  ${B.length?`<details class="more"><summary>Resto del equipo (${B.length})</summary><div class="list">${B.map(person).join("")}</div></details>`:""}
  <h2 class="sec">Importes de cada programa</h2>${monthNav()}<div class="list">${allPrograms().filter(p=>P_VIS.includes(p.status)).map(p=>{const r=feeOf(p.id,S.month),h=airHours(p.id,S.month),v=airing(p,S.month+"-01",monthEnd(S.month)).v;return `<button class="row" data-fee="${esc(p.id)}"><div class="main"><div class="t">${esc(p.name)}</div><div class="s">${esc(h?hrs(h)+" de aire en el mes"+(r?" · "+money(v,"ARS"):""):p.status==="Al aire"?"Sin horas de aire en el mes":p.status)}${costOf(p.id,S.month)||prodOf(p.id,S.month)?"<br>"+esc([costOf(p.id,S.month)&&"Operativo "+money(costOf(p.id,S.month),"ARS"),prodOf(p.id,S.month)&&"Producción "+money(prodOf(p.id,S.month),"ARS")].filter(Boolean).join(" · ")):""}</div></div><div class="r">${r?money(r,"ARS")+`<small class="st-mute">${unitText(feeRow(p.id,S.month).unit)}</small>`:isFree(p.id)?"No se cobra":"Sin valor"}</div></button>`}).join("")}</div>`;
}
function openWage(s){
  if(!s)return;const due=S.data.shifts.filter(x=>x.person===s.id&&x.status!=="Pagada");
  const sh=openSheet(`<h2>${esc(s.name)}</h2><form class="form"><label for="wt">Cómo cobra<select id="wt">${RATE.map(r=>`<option ${r===(s.rateType||"Por hora")?"selected":""}>${r}</option>`).join("")}</select></label><label for="wv">Valor ($)<input id="wv" type="number" inputmode="decimal" min="0" step="any" value="${esc(s.rate==null?"":s.rate)}"></label>
   ${due.length?`<label class="ck full"><input type="checkbox" id="wa" checked>Aplicarlo también a ${due.length===1?"su jornada sin pagar":"sus "+due.length+" jornadas sin pagar"}</label>`:""}</form><p class="ro" style="margin:10px 0 0">Las jornadas nuevas toman este valor. Las que ya se pagaron no cambian.</p>
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar</button></div>`);
  S.form={collect:()=>null};sh.querySelector("form").onsubmit=e=>e.preventDefault();sh.querySelector("#x").onclick=closeSheet;
  sh.querySelector("#ok").onclick=async e=>{const rateType=$("wt").value,v=$("wv").value,rate=rateType==="Sin cargo"||v===""?null:Number(v);if(rateType!=="Sin cargo"&&!(rate>0))return toast("Poné el valor");
    const by={updatedBy:S.me.name,updatedAt:Date.now()},all=$("wa")&&$("wa").checked;e.target.disabled=true;
    try{await S.db.collection("staff").doc(s.id).update({rateType,rate,...by});if(all)for(const x of due)await S.db.collection("shifts").doc(x.id).update({rateType,rate,...by});closeSheet();toast("Valor guardado")}catch(x){e.target.disabled=false;fail(x)}};
}
// Agrega o cambia el valor que rige desde ese mes, solo si es distinto del que ya regía
function withRow(list,from,v,unit){
  list=list||[];const now=inForce(list,from),same=now&&Number(now.rate)===Number(v)&&(now.unit||"hora")===(unit||"hora");
  if(same||(v===""||v==null)&&!now)return list;return[...list.filter(x=>x.from!==from),Object.assign({from,rate:Number(v||0)},unit?{unit}:{})];
}
function openFee(p){
  if(!p)return;const d=feeDoc(p.id),l=[...(d.list||[])].sort((a,b)=>b.from.localeCompare(a.from));
  const sh=openSheet(`<h2>${esc(p.name)}</h2><form class="form"><label class="full" for="fc">Se le cobra<select id="fc">${Object.entries(UNIT).map(([k,t])=>`<option value="${k}" ${!d.free&&k===((feeRow(p.id,S.month)||{}).unit||"hora")?"selected":""}>${t}</option>`).join("")}<option value="1" ${d.free?"selected":""}>No se cobra</option></select></label><label for="fv">Costo del servicio ($)<input id="fv" type="number" inputmode="decimal" min="0" step="any" value="${esc(d.free?"":feeOf(p.id,S.month)||"")}"></label><label for="fm">Desde el mes<input id="fm" type="month" value="${S.month}"></label><label for="fo">Costo operativo por mes ($)<input id="fo" type="number" inputmode="decimal" min="0" step="any" value="${esc(costOf(p.id,S.month)||"")}"></label><label for="fpr">Producción por mes ($)<input id="fpr" type="number" inputmode="decimal" min="0" step="any" value="${esc(prodOf(p.id,S.month)||"")}"></label><label class="full" for="fn">Qué se arregló con el proyecto<textarea id="fn">${esc(d.note||"")}</textarea></label></form>
   ${l.length?`<div class="panel" style="margin-top:14px"><h3>Valores cargados</h3>${l.map((x,i)=>`<div class="ln2"><span>${money(x.rate,"ARS")} ${unitText(x.unit)}, desde ${monthName(x.from)}</span><button type="button" class="btn ghost" data-rm="${i}">Quitar</button></div>`).join("")}</div>`:""}
   <p class="ro" style="margin:10px 0 0">Si más adelante cambia el arreglo, cargá el valor nuevo con su mes: los meses anteriores quedan como estaban.</p>
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn" id="ok">Guardar</button></div>`);
  S.form={collect:()=>null};sh.querySelector("form").onsubmit=e=>e.preventDefault();sh.querySelector("#x").onclick=closeSheet;
  const put=async(b,data,msg)=>{b.disabled=true;try{await S.db.collection("programs_rates").doc(p.id).set({list:l,costs:d.costs||[],prods:d.prods||[],note:d.note||"",free:!!d.free,...data,updatedBy:S.me.name,updatedAt:Date.now()});toast(msg);return 1}catch(x){b.disabled=false;fail(x)}};
  sh.querySelectorAll("[data-rm]").forEach(b=>b.onclick=async()=>{if(!b.dataset.s){b.dataset.s=1;b.textContent="¿Quitar?";return}if(await put(b,{list:l.filter((_,i)=>i!==+b.dataset.rm)},"Valor quitado"))openFee(p)});
  const sync=()=>{$("fv").disabled=$("fc").value==="1"};$("fc").onchange=sync;sync();
  sh.querySelector("#ok").onclick=async e=>{const v=$("fv").value,from=$("fm").value,note=$("fn").value.trim(),unit=$("fc").value;if(!/^\d{4}-\d{2}$/.test(from))return toast("Elegí desde qué mes");
    const costs=withRow(d.costs,from,$("fo").value),prods=withRow(d.prods,from,$("fpr").value);if(unit==="1"){if(await put(e.target,{free:true,note,costs,prods},"Marcado: no se cobra"))closeSheet();return}if(v===""&&$("fo").value===""&&$("fpr").value===""||v!==""&&!(Number(v)>=0))return toast("Poné al menos un importe");
    if(await put(e.target,{list:v===""?l:[...l.filter(x=>x.from!==from),{from,rate:Number(v),unit}],costs,prods,free:false,note},"Valor guardado"))closeSheet()};
}

// ---------- facturación ----------
const dual=l=>{const u=sum(l.filter(x=>x.currency==="USD"),x=>x.amount),a=sum(l.filter(x=>x.currency!=="USD"),x=>x.amount);return money(a,"ARS")+(u?" + "+money(u,"USD"):"")};
async function prepareInvoices(b){
  const ym=S.month,tk=iso(new Date()),last=iso(addDays(parse(shiftMonth(ym,1)+"-01"),-1)),L=allPrograms().map(p=>[p,airing(p,ym+"-01",last)]).filter(([,a])=>a.h);
  // Lo ya preparado se recalcula solo si nadie lo tocó a mano ni se facturó
  const todo=L.filter(([p,a])=>{const x=S.data.invoices.find(x=>x.id===p.id+"_"+ym);return a.v&&(!x||x.status==="A facturar"&&!x.updatedBy&&x.amount!==Math.round(a.v))}),none=L.filter(([p,a])=>!a.v&&!isFree(p.id)).map(([p])=>p.name);
  b.disabled=true;
  try{for(const [p,a] of todo)await S.db.collection("invoices").doc(p.id+"_"+ym).set({concept:((feeRow(p.id,ym)||{}).unit==="mes"?"Servicio mensual":(feeRow(p.id,ym)||{}).unit==="emision"?a.n+(a.n===1?" programa":" programas"):hrs(a.h)+" de aire")+" de "+monthName(ym),program:p.id,client:"",date:tk.slice(0,7)===ym?tk:last,number:"",amount:Math.round(a.v),currency:"ARS",status:"A facturar",due:"",paidAt:"",method:"",notes:"",createdAt:Date.now(),createdBy:S.me.name});
    toast(none.length?`Falta el costo del servicio de: ${none.join(", ")}`:todo.length?(todo.length===1?"1 factura preparada":todo.length+" facturas preparadas"):L.length?"Lo de este mes ya estaba preparado":"No hay horas de aire en este mes")}catch(x){fail(x)}
  b.disabled=false;
}

// ---------- sponsors ----------
// Los pagos son facturas (invoices) con sponsor: por eso entran solos en Facturación y en los reportes. Los productos van en deliveries.
function openSponsor(s){
  const byDue=(a,b)=>(a.due||a.date).localeCompare(b.due||b.date),I=S.data.invoices.filter(x=>x.sponsor===s.id).sort(byDue),E=S.data.deliveries.filter(x=>x.sponsor===s.id).sort((a,b)=>a.date.localeCompare(b.date)),tk=iso(new Date());
  const open=I.filter(x=>["A facturar","Facturada"].includes(x.status)),dues=sponsorDues(s),cash=!/^Prod/.test(s.gives||"");
  const f=[["Estado",s.status],["Programa",pName(s.program)],["Qué aporta",s.gives],["Pago",cash&&s.value?money(s.value,s.currency)+(s.freq==="Todos los meses"?" por mes":""):""],["Primer pago",s.start&&nice(s.start)],["Termina",s.end&&nice(s.end)],["Contacto",s.contact],["Responsable",s.owner]].filter(x=>x[1]),full=[["Productos o servicios",s.products],["Recibe a cambio",s.counter],["Próximo paso",s.next],["Notas",s.notes]].filter(x=>x[1]);
  const row=(c,x,t,sub,r)=>`<button class="row" data-it="${c}:${esc(x.id)}"><div class="main"><div class="t">${esc(t)}</div><div class="s">${esc(sub)}</div></div><div class="r">${esc(r)}<small class="${stClass(x.status)}">${esc(x.status)}</small></div></button>`;
  const sh=openSheet(`<h2>${esc(s.brand)}</h2><dl class="facts">${f.map(([a,b])=>`<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join("")}${full.map(([a,b])=>`<div class="full"><dt>${a}</dt><dd style="font-weight:400;white-space:pre-line">${esc(b)}</dd></div>`).join("")}</dl>
   <div class="panel"><h3>Pagos</h3><p class="ro" style="margin:0 0 10px">Pagó ${dual(I.filter(x=>x.status==="Cobrada"))} · falta cobrar ${dual(open)}${open[0]?` · ${(open[0].due||open[0].date)<tk?"vencido desde":"próximo:"} ${nice(open[0].due||open[0].date)}`:""}</p><div class="list">${I.map(x=>row("invoices",x,nice(x.due||x.date),x.concept,money(x.amount,x.currency))).join("")||'<div class="emptybox">Sin pagos cargados.</div>'}</div><div class="actions">${dues.length?`<button class="btn" id="dues">${dues.length===1?"Cargar el pago acordado":"Cargar los "+dues.length+" pagos acordados"}</button>`:""}<button class="btn ghost" id="pay">Agregar pago</button></div></div>
   <div class="panel"><h3>Productos y servicios</h3><div class="list">${E.map(x=>row("deliveries",x,(x.qty>1?x.qty+" × ":"")+x.what,[nice(x.date),x.place].filter(Boolean).join(" · "),money(x.amount,"ARS"))).join("")||'<div class="emptybox">Sin entregas cargadas.</div>'}</div><div class="actions"><button class="btn ghost" id="give">Agregar entrega</button></div></div>
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cerrar</button><button class="btn" id="ed">Editar sponsor</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;sh.querySelector("#ed").onclick=()=>openForm("sponsors",s);
  sh.querySelector("#pay").onclick=()=>openForm("invoices",null,{sponsor:s.id,program:s.program||"",concept:"Sponsor "+s.brand,amount:s.value,currency:s.currency==="USD"?"USD":"ARS",due:tk,method:s.method||""});
  sh.querySelector("#give").onclick=()=>openForm("deliveries",null,{sponsor:s.id,what:""});
  sh.querySelectorAll("[data-it]").forEach(b=>b.onclick=()=>{const [c,id]=b.dataset.it.split(":");openForm(c,S.data[c].find(x=>x.id===id))});
  const du=sh.querySelector("#dues");if(du)du.onclick=async()=>{du.disabled=true;try{for(const d of dues)await S.db.collection("invoices").doc("sp_"+s.id+"_"+d.slice(0,7)).set({concept:"Sponsor "+s.brand+(s.freq==="Todos los meses"?", "+monthName(d.slice(0,7)):""),program:s.program||"",sponsor:s.id,client:"",date:d,due:d,number:"",amount:Number(s.value),currency:s.currency==="USD"?"USD":"ARS",status:"A facturar",paidAt:"",method:s.method||"",notes:"",createdAt:Date.now(),createdBy:S.me.name});toast("Pagos cargados");openSponsor(s)}catch(x){du.disabled=false;fail(x)}};
}
// Fechas acordadas que todavía no tienen pago cargado. Mensual: mismo día de cada mes (o el último, si el mes es más corto)
function sponsorDues(s){
  if(!s.start||!(s.value>0)||/^Prod/.test(s.gives||"")||s.status!=="Cerrado")return[];
  const out=[],day=+s.start.slice(8);
  if(s.freq!=="Todos los meses")out.push(s.start);
  else{const end=s.end||s.start.slice(0,4)+"-12-31";for(let ym=s.start.slice(0,7),n=0;n<36;n++,ym=shiftMonth(ym,1)){const last=addDays(parse(shiftMonth(ym,1)+"-01"),-1).getDate(),d=ym+"-"+pad(Math.min(day,last));if(d>end)break;out.push(d)}}
  return out.filter(d=>!S.data.invoices.some(x=>x.id==="sp_"+s.id+"_"+d.slice(0,7)));
}

// ---------- auditoría (solo en la web: la escribe el servidor) ----------
const AUD={programs:"Programas",programs_off:"Programas",programs_notes:"Notas internas",programs_rates:"Costo del servicio",invoices:"Facturación",moves:"Altas y bajas",deliveries:"Productos de sponsors",config:"Tarifas de estudio",team:"Usuarios",guests:"Usuarios"};
const AKEY={passHash:"Contraseña",list:"Costo del servicio",costs:"Costo operativo",prods:"Producción",dates:"Fechas asignadas",free:"No se cobra",note:"Arreglo",text:"Nota",skip:"Días que no sale",to:"Último día",alias:"Otros nombres",approvedBy:"Aprobó",hourTech:"Hora técnica",hourFull:"Hora completa",minHours:"Jornada mínima",deposit:"Seña",validity:"Validez",type:"Tipo",reason:"Motivo",rate:"Valor",name:"Nombre",title:"Título"};
function audVal(k,v){
  if(v==null)return"vacío";if(k==="passHash")return"•••";if(k==="logo")return"imagen";if(typeof v==="boolean")return v?"sí":"no";
  if(k==="program")return pName(v)||v;if(k==="person")return staffName(v)||v;if(k==="sponsor")return sponsorName(v)||v;if(k==="day")return DAYS[v]||v;
  if(k==="crew")return v.map(x=>x.name||x).join(", ")||"nadie";if(k==="list"||k==="costs"||k==="prods")return v.map(x=>money(x.rate,"ARS")+(k==="list"?" "+unitText(x.unit):"")+" desde "+monthName(x.from)).join("; ")||"ninguno";if(k==="dates")return v.map(x=>nice(x.date)+" "+span(x)).join("; ")||"ninguna";if(k==="skip")return v.map(nice).join(", ")||"ninguno";
  if(k==="checklist")return CHECK.filter(([c])=>v[c]).map(x=>x[1]).join(", ")||"nada";
  if(typeof v==="number")return["amount","rate","value","budget","extras","hourTech","hourFull","valueUSD"].includes(k)?money(v,k==="valueUSD"?"USD":""):String(v);
  if(/^\d{4}-\d{2}-\d{2}$/.test(v))return longDate(v);return typeof v==="object"?JSON.stringify(v):String(v);
}
async function loadAudit(){S.audBusy=1;S.audOld=0;try{S.aud=(await WEB.history()).items}catch(e){toast(e.message||"No se pudo cargar")}S.audBusy=0;if(S.tab==="audit"&&!$("dlg").open)render()}
function viewAudit(){
  if(!S.aud)return'<p class="ro">Cargando…</p>';
  const who=S.filter.audit||"",names=[...new Set(S.aud.map(x=>x.quien))].sort();
  let L=S.aud.filter(x=>!who||x.quien===who);
  const lab=(c,k)=>{const f=SCHEMAS[c==="programs_off"?"programs":c],y=f&&f.fields.find(q=>q.k===k);return AKEY[k]&&!y?AKEY[k]:y?y.l.replace(/ \(.*\)/,""):AKEY[k]||k};
  const nm=x=>{const p=Object.fromEntries(x.cambios.map(c=>[c[0],c[2]==null?c[1]:c[2]]));return x.nombre||pName(x.id)||staffName(p.person||(S.data.shifts.find(s=>s.id===x.id)||{}).person)||""};
  if(S.q){const q=norm(S.q);L=L.filter(x=>norm([nm(x),x.quien,AUD[x.col]||MOD[x.col],...x.cambios.flatMap(c=>[lab(x.col,c[0]),audVal(c[0],c[1]),audVal(c[0],c[2])])].join(" ")).includes(q))}
  const verb={alta:"cargó",cambio:"cambió",baja:"borró"};
  return `<div class="head"><h1>Auditoría</h1></div><p class="ro">Quién cambió qué y cuándo. Se registra solo y nadie lo puede editar. Se ven los últimos 500 movimientos.</p>
  <input class="search" type="search" placeholder="Buscar" value="${esc(S.q)}" id="q" aria-label="Buscar"><div class="chips"><button class="chip" data-filter="audit" data-val="" aria-pressed="${!who}">Todos</button>${names.map(n=>`<button class="chip" data-filter="audit" data-val="${esc(n)}" aria-pressed="${who===n}">${esc(n.split(" ")[0])}</button>`).join("")}</div>
  ${L.length?`<div class="list">${L.map(x=>{const d=new Date(x.cuando),C=x.cambios.filter(c=>x.op==="cambio"||c[1]!=null||c[2]!=null);return `<div class="row" style="cursor:default"><div class="main"><div class="t">${esc(x.quien)} ${verb[x.op]} ${esc(nm(x)||"un dato")}</div><div class="s">${esc(AUD[x.col]||MOD[x.col]||x.col)} · ${nice(iso(d))}, ${pad(d.getHours())}:${pad(d.getMinutes())}</div>${x.op==="cambio"?C.map(c=>`<div class="chg"><b>${esc(lab(x.col,c[0]))}:</b> ${esc(audVal(c[0],c[1]))} → ${esc(audVal(c[0],c[2]))}</div>`).join(""):`<details class="more" style="margin-top:4px"><summary>Ver datos</summary>${C.map(c=>`<div class="chg"><b>${esc(lab(x.col,c[0]))}:</b> ${esc(audVal(c[0],c[2]==null?c[1]:c[2]))}</div>`).join("")}</details>`}</div></div>`}).join("")}</div>`:'<div class="emptybox">Todavía no hay cambios registrados.</div>'}`;
}

// ---------- altas y bajas ----------
async function putProgram(ref,out){
  const to=P_VIS.includes(out.status)?"programs":"programs_off",other=to==="programs"?"programs_off":"programs";
  await S.db.collection(to).doc(ref).set(out);if(S.data[other].some(x=>x.id===ref))await S.db.collection(other).doc(ref).delete();
}
// Guarda una copia de los datos del momento: la constancia se puede volver a emitir igual aunque el programa cambie
const moveData=(p,type,date,reason,rate)=>({type,program:p.id,name:p.name,date,reason,day:p.day==null?"":p.day,start:p.start||"",end:p.end||"",model:p.model||"",freq:p.freq||"Semanal",social:socials(p).map(x=>x[1]).join(" · "),crew:(p.crew||[]).map(c=>staffName(c.id)||c.name),rate:rate||0,unit:(feeRow(p.id,(date||"").slice(0,7))||{}).unit||"hora",by:S.me.name,createdAt:Date.now()});
function openMove(p,type){
  const alta=type==="Alta",tk=iso(new Date()),r=feeOf(p.id,tk.slice(0,7));
  const sh=openSheet(`<h2>${alta?"Dar de alta":"Dar de baja"}: ${esc(p.name)}</h2><form class="form"><label class="full" for="md">${alta?"Primera emisión":"Fecha de baja (último día que cuenta)"}<input id="md" type="date" value="${tk}" ${alta?"":`max="${tk}"`}></label>
   ${alta?`<label class="full" for="mw">Día de emisión<select id="mw">${[1,2,3,4,5,6,0].map(d=>`<option value="${d}" ${String(p.day)===String(d)?"selected":""}>${DAYS[d]}</option>`).join("")}</select></label><label for="ms">Desde<input id="ms" type="time" value="${esc(p.start||"")}"></label><label for="me">Hasta<input id="me" type="time" value="${esc(p.end||"")}"></label><label class="full" for="mr">Costo del servicio ($, ${unitText((feeRow(p.id,tk.slice(0,7))||{}).unit)})<input id="mr" type="number" inputmode="decimal" min="0" step="any" value="${r||""}"></label>`:""}
   <label class="full" for="mn">${alta?"Observaciones":"Motivo"}<textarea id="mn"></textarea></label></form>
   <p class="ro" style="margin:10px 0 0">${alta?"Pasa a “Al aire” y entra solo en la agenda.":"Sale de la agenda y pasa a “Archivado”. No se borra nada: conserva su historia y se puede dar de alta otra vez."} Al guardar se emite la constancia.</p>
   <div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button><button class="btn ${alta?"":"danger"}" id="ok">${alta?"Dar de alta":"Dar de baja"}</button></div>`);
  S.form={collect:()=>null};sh.querySelector("form").onsubmit=e=>e.preventDefault();sh.querySelector("#x").onclick=closeSheet;
  sh.querySelector("#ok").onclick=async e=>{
    const date=$("md").value;if(!date)return toast("Falta la fecha");if(!alta&&date>tk)return toast("La baja no puede tener fecha futura");
    const out=Object.assign({},p,{updatedAt:Date.now(),updatedBy:S.me.name});delete out.id;let rate=r;
    if(alta){Object.assign(out,{status:"Al aire",from:date,to:"",day:$("mw").value,start:$("ms").value,end:$("me").value});if(!out.start||!out.end||out.start===out.end)return toast("Completá el horario");
      if(parse(date).getDay()!==Number(out.day))return toast("La primera emisión tiene que caer "+DAYS[out.day].toLowerCase());rate=Number($("mr").value||0)}
    else Object.assign(out,{status:"Archivado",to:date});
    e.target.disabled=true;
    try{
      await putProgram(p.id,out);
      const from=date.slice(0,7);if(alta&&rate&&rate!==feeOf(p.id,from)){const d=feeDoc(p.id);await S.db.collection("programs_rates").doc(p.id).set({...d,id:undefined,free:false,list:[...(d.list||[]).filter(x=>x.from!==from),{from,rate,unit:(feeRow(p.id,tk.slice(0,7))||{}).unit||"hora"}],updatedBy:S.me.name,updatedAt:Date.now()})}
      const m=moveData(Object.assign({id:p.id},out),type,date,$("mn").value.trim(),rate);await S.db.collection("moves").add(m);toast(alta?"Programa dado de alta":"Programa dado de baja");openMoveDoc(m);
    }catch(x){e.target.disabled=false;fail(x)}};
}
function moveDoc(m){
  const alta=m.type==="Alta",p=program(m.program)||{name:m.name};
  return{file:`NEXO_${m.type.toLowerCase()}_${norm(m.name).replace(/ /g,"-")}_${m.date}`,title:`Constancia de ${m.type.toLowerCase()}`,sub:m.name,blocks:[{hero:Object.assign({},p,{name:m.name})},
    {text:alta?`NEXO Studios deja constancia del alta del programa “${m.name}” a partir del ${longDate(m.date)}.`:`NEXO Studios deja constancia de la baja del programa “${m.name}” con fecha ${longDate(m.date)}.`},
    {h:"Datos del programa"},{facts:[["Día",m.day!==""?DAYS[m.day]:"A confirmar"],["Horario",m.start?span(m):"A confirmar"],["Modalidad",m.model],["Frecuencia",m.freq],["Redes",m.social],["Costo del servicio",m.rate?money(m.rate,"ARS")+" "+unitText(m.unit):""],["Equipo técnico",(m.crew||[]).join(", ")],[alta?"Observaciones":"Motivo",m.reason],["Emitió",m.by]].filter(x=>x[1])},{sign:["Por NEXO Studios","Por el programa"]}]};
}
function openMoveDoc(m){
  const doc=moveDoc(m),sh=openSheet(`<h2>${esc(doc.title)}</h2><div class="actions" style="margin:0"><button class="btn" id="dPdf">PDF</button><button class="btn ghost" id="dImg">Imagen</button><div class="grow"></div><button class="btn ghost" id="x">Cerrar</button></div><div class="paper" id="dPrev"></div>`);
  sh.querySelector("#x").onclick=closeSheet;bindDoc(sh,doc,"#dPdf","#dImg","#dPrev");
}

// ---------- reportes ----------
const longDate=s=>nice(s)+" de "+s.slice(0,4);
const PER={dia:"Diario",semana:"Semanal",mes:"Mensual"},KIND={general:"Control general",contable:"Contable",admin:"Administrativo"};
function repRange(){const {per,day}=S.rep;if(per==="dia")return[day,day];if(per==="semana"){const w=mondayOf(parse(day));return[iso(w),iso(addDays(w,6))]}const ym=day.slice(0,7);return[ym+"-01",iso(addDays(parse(shiftMonth(ym,1)+"-01"),-1))]}
function repLabel(){const {per,day}=S.rep,[a,b]=repRange();return per==="dia"?`${DAYS[parse(day).getDay()]} ${longDate(day)}`:per==="semana"?`${nice(a)} al ${longDate(b)}`:monthName(day.slice(0,7)).replace(/^./,c=>c.toUpperCase())}
function reportDoc(){
  const {per,kind}=S.rep,[a,b]=repRange(),tk=iso(new Date()),D=S.data,inR=d=>!!d&&d>=a&&d<=b,ars=x=>x.currency!=="USD",short=d=>d?pad(parse(d).getDate())+"/"+d.slice(5,7):"";
  const air=allPrograms().map(p=>[p,airing(p,a,b)]).filter(([,x])=>x.n),SH=D.shifts.filter(s=>inR(s.date)),EX=D.expenses.filter(x=>inR(x.date)).sort((x,y)=>x.date.localeCompare(y.date));
  const billed=D.invoices.filter(x=>["Facturada","Cobrada"].includes(x.status)&&inR(x.date)),gift=D.invoices.filter(x=>x.status==="No se cobra"&&inR(x.date)),got=D.invoices.filter(x=>x.status==="Cobrada"&&inR(x.paidAt)),open=D.invoices.filter(x=>x.status==="Facturada"),draft=D.invoices.filter(x=>x.status==="A facturar"&&(x.due||x.date)<=(b>tk?b:tk));
  const wage=sum(SH,s=>shiftCalc(s).amount),paidW=sum(D.shifts.filter(s=>s.status==="Pagada"&&inR(s.paidAt||s.date)),s=>shiftCalc(s).amount),exA=sum(EX.filter(ars),x=>x.amount),exP=sum(EX.filter(x=>ars(x)&&x.status==="Pagado"),x=>x.amount);
  const bA=sum(billed.filter(ars),x=>x.amount),gA=sum(got.filter(ars),x=>x.amount),moves=D.moves.filter(m=>inR(m.date)).sort((x,y)=>x.date.localeCompare(y.date)),hAir=sum(air,x=>x[1].h),vAir=sum(air,x=>x[1].v);
  const B=[],tone=n=>n<0?"bad":"ok",usd=[...billed,...got,...EX].some(x=>x.currency==="USD"),nameOf=payer;
  const kpiMoney=[["Facturado",dual(billed)],["Cobrado",dual(got),"ok"],["Costos (equipo y gastos)",dual([{amount:wage},...EX])],["Resultado",money(bA-wage-exA,"ARS"),tone(bA-wage-exA)]],kpiOps=[["Emisiones",String(sum(air,x=>x[1].n))],["Horas de aire",hrs(hAir)],["Horas del equipo",hrs(sum(SH,s=>shiftCalc(s).h))],["Altas y bajas",String(moves.length)]];
  if(kind!=="admin")B.push({kpi:kpiMoney});if(kind!=="contable")B.push({kpi:kpiOps});
  const T=(h,cols,rows,empty,tot,colors)=>{B.push({h});if(rows.length)B.push({table:{cols,rows,tot,colors}});else B.push({text:empty,mute:1})};
  const sponsorTable=()=>{
    const L=D.sponsors.filter(s=>s.status==="Cerrado"||D.invoices.some(x=>x.sponsor===s.id)||D.deliveries.some(x=>x.sponsor===s.id)).sort((x,y)=>x.brand.localeCompare(y.brand));
    T("Sponsors",[["Sponsor",.24],["Programa",.24],["Cobrado",.16,1],["Pendiente",.16,1],["Productos recibidos",.2]],L.map(s=>[s.brand,pName(s.program)||"—",dual(got.filter(x=>x.sponsor===s.id)),dual([...open,...draft].filter(x=>x.sponsor===s.id)),D.deliveries.filter(x=>x.sponsor===s.id&&x.status==="Recibido"&&inR(x.date)).map(x=>(x.qty>1?x.qty+" × ":"")+x.what).join(", ")||"—"]),"No hay sponsors cerrados.");
  };
  if(kind!=="admin"){
    T("Facturación",[["Fecha",.11],["Programa o cliente",.33],["Concepto",.26],["Estado",.13],["Monto",.17,1]],billed.map(x=>[short(x.date),nameOf(x),x.concept+(x.number?" · N.º "+x.number:""),x.status,money(x.amount,x.currency)]),"No se emitieron facturas en este período.",["Total","","","",dual(billed)]);
    const pend=[...open,...draft].sort((x,y)=>(x.due||x.date).localeCompare(y.due||y.date));
    T("Pendiente a la fecha de emisión",[["Programa o cliente",.4],["Estado",.22],["Vence",.18],["Monto",.2,1]],pend.map(x=>[nameOf(x),x.status==="Facturada"&&x.due&&x.due<tk?"Vencida":x.status==="Facturada"?"Sin cobrar":"A facturar",short(x.due)||"—",money(x.amount,x.currency)]),"No hay nada pendiente de facturar ni de cobrar.",["Total","","",dual(pend)]);
    if(gift.length)T("No se cobra",[["Fecha",.11],["Programa, sponsor o cliente",.37],["Concepto",.32],["Valor",.2,1]],gift.map(x=>[short(x.date),nameOf(x),x.concept,money(x.amount,x.currency)]),"",["Total","","",dual(gift)]);
    sponsorTable();
    T("Gastos",[["Fecha",.11],["Concepto",.4],["Categoría",.19],["Estado",.13],["Monto",.17,1]],EX.map(x=>[short(x.date),x.concept+(x.program?" · "+pName(x.program):""),x.category||"",x.status||"",money(x.amount,x.currency)]),"No hay gastos cargados en este período.",["Total","","","",dual(EX)]);
    B.push({h:"Movimiento de caja"},{table:{cols:[["Concepto",.75],["Monto",.25,1]],rows:[["Cobrado",money(gA,"ARS")],["Jornadas pagadas",money(-paidW,"ARS")],["Gastos pagados",money(-exP,"ARS")]],tot:["Saldo del período",money(gA-paidW-exP,"ARS")]}});
  }
  T("Programas al aire",[["Programa",.42],["Emisiones",.16,1],["Horas",.16,1],["Valor del servicio",.26,1]],air.map(([p,x])=>[p.name,String(x.n),hrs(x.h),x.v?money(x.v,"ARS"):isFree(p.id)?"No se cobra":"Sin valor"]),"No hubo programas al aire en este período.",["Total",String(sum(air,x=>x[1].n)),hrs(hAir),money(vAir,"ARS")],air.map(([p])=>hex6(p.accent,"#F01010")));
  const by={};SH.forEach(s=>{const c=shiftCalc(s),o=by[s.person]||(by[s.person]={h:0,due:0,paid:0});o.h+=c.h;o[s.status==="Pagada"?"paid":"due"]+=c.amount});const who=Object.keys(by).sort((x,y)=>staffName(x).localeCompare(staffName(y))),tt=k=>sum(who,i=>by[i][k]);
  T("Equipo",[["Persona",.4],["Horas",.16,1],["A pagar",.22,1],["Pagado",.22,1]],who.map(i=>[staffName(i)||"Sin nombre",hrs(by[i].h),money(by[i].due,"ARS"),money(by[i].paid,"ARS")]),"No hay jornadas cargadas en este período.",["Total",hrs(tt("h")),money(tt("due"),"ARS"),money(tt("paid"),"ARS")]);
  if(kind==="admin")sponsorTable();
  if(kind!=="contable"){
    T("Altas y bajas de programas",[["Fecha",.11],["Programa",.34],["Movimiento",.15],["Detalle",.4]],moves.map(m=>[short(m.date),m.name,m.type,[m.reason,"por "+m.by].filter(Boolean).join(" · ")]),"Sin altas ni bajas en este período.");
    const PR=D.projects.filter(p=>inR(p.date)).sort((x,y)=>x.date.localeCompare(y.date));
    T("Grabaciones de clientes",[["Fecha",.11],["Proyecto",.45],["Etapa",.24],["Presupuesto",.2,1]],PR.map(p=>[short(p.date),p.title+(p.client?" · "+p.client:""),p.stage||"",money(budget(p).total,"ARS")]),"Sin grabaciones de clientes en este período.");
  }
  if(kind==="general"){
    const L=[],on=D.programs.filter(p=>p.status==="Al aire"),add=(l,t)=>{if(l.length)L.push([t,l.join(", ")])};
    add(on.filter(p=>!p.start||!p.end).map(p=>p.name),"Programas sin horario completo");add(on.filter(p=>!isFree(p.id)&&!feeOf(p.id,b.slice(0,7))).map(p=>p.name),"Programas sin costo del servicio");add(on.filter(p=>!(p.crew||[]).length).map(p=>p.name),"Programas sin equipo");
    const nv=new Set(SH.filter(s=>s.rateType!=="Sin cargo"&&!shiftCalc(s).amount).map(s=>staffName(s.person)));add([...nv],"Jornadas sin valor");add([...new Set([...open,...draft.filter(x=>x.sponsor)].filter(x=>x.due&&x.due<tk).map(nameOf))],"Cobros vencidos");add(D.deliveries.filter(x=>x.status==="Pendiente"&&x.date<tk).map(x=>x.what+" ("+sponsorName(x.sponsor)+")"),"Productos que no llegaron");
    add([...D.projects.filter(p=>p.budgetStatus==="Para aprobar").map(p=>p.title),...D.budgets.filter(x=>x.status==="Para aprobar").map(x=>x.concept)],"Presupuestos para aprobar");add(D.equipment.filter(e=>["En reparación","Falta"].includes(e.status)).map(e=>e.name),"Equipos en reparación o faltantes");
    T("Para resolver",[["Tema",.36],["Detalle",.64]],L,"Todo al día.");
  }
  B.push({text:"Resultado: facturado menos jornadas y gastos del período, en pesos."+(usd?" Los montos en dólares se muestran aparte y no entran en el resultado ni en la caja.":"")+" Reporte de gestión interna: no reemplaza facturas ni balances.",mute:1});
  return{file:`NEXO_reporte-${PER[per].toLowerCase()}_${KIND[kind].toLowerCase().replace(/ /g,"-")}_${per==="mes"?a.slice(0,7):a}`,title:`Reporte ${PER[per].toLowerCase()}`,sub:repLabel(),tag:KIND[kind],blocks:B};
}
function viewReports(){
  const R=S.rep,chips=(o,k)=>`<div class="chips">${Object.entries(o).map(([v,l])=>`<button class="chip" data-rep="${k}:${v}" aria-pressed="${R[k]===v}">${l}</button>`).join("")}</div>`,mv=[...S.data.moves].sort((a,b)=>b.date.localeCompare(a.date)||b.createdAt-a.createdAt);
  return `<div class="head"><h1>Reportes</h1></div>${chips(PER,"per")}${chips(KIND,"kind")}
  <div class="weeknav"><button class="iconbtn" data-step="-1" aria-label="Período anterior">‹</button><div class="lbl">${esc(repLabel())}</div><button class="btn ghost" data-step="0">Hoy</button><button class="iconbtn" data-step="1" aria-label="Período siguiente">›</button></div>
  <div class="actions" style="margin:0"><button class="btn" id="rPdf">Descargar PDF</button><button class="btn ghost" id="rImg">Descargar imagen</button></div><div class="paper" id="rPrev"></div>
  <h2 class="sec">Altas y bajas</h2><p class="ro" style="margin-top:0">Para emitir una nueva, abrí el programa y tocá “Dar de alta” o “Dar de baja”.</p>${mv.length?`<div class="list">${mv.map(m=>`<button class="row" data-move="${esc(m.id)}"><div class="main"><div class="t">${esc(m.name)}</div><div class="s">${esc([longDate(m.date),m.reason].filter(Boolean).join(" · "))}</div></div><div class="r"><small class="${m.type==="Alta"?"st-ok":"st-bad"}">${esc(m.type)}</small></div></button>`).join("")}</div>`:'<div class="emptybox">Todavía no hay altas ni bajas registradas.</div>'}`;
}
function bindReports(root,on){
  on("[data-rep]",b=>{const [k,v]=b.dataset.rep.split(":");S.rep[k]=v;render()});
  on("[data-step]",b=>{const n=+b.dataset.step,R=S.rep;R.day=!n?iso(new Date()):R.per==="dia"?iso(addDays(parse(R.day),n)):R.per==="semana"?iso(addDays(parse(R.day),7*n)):shiftMonth(R.day.slice(0,7),n)+"-01";render()});
  on("[data-move]",b=>openMoveDoc(S.data.moves.find(m=>m.id===b.dataset.move)));
  if(root.querySelector("#rPdf"))bindDoc(root,reportDoc(),"#rPdf","#rImg","#rPrev");
}

// ---------- documentos (PDF e imagen) ----------
// Se dibuja una sola vez en canvas. La imagen es una tira continua; el PDF, hojas A4 con esas mismas partes.
const DW=1240,DH=1754,DM=80,F=(w,s,d)=>`${w} ${s}px ${d?'"Space Grotesk",':""}Inter,system-ui,sans-serif`;
const loadImg=s=>new Promise(ok=>{if(!s)return ok(null);const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=s});
async function drawDoc(doc,paged){
  await Promise.all(["600 20px Inter","400 20px Inter",'700 40px "Space Grotesk"'].map(f=>document.fonts.load(f).catch(()=>{})));
  const logo=await loadImg(IMG.nexo),m=document.createElement("canvas").getContext("2d"),IW=DW-2*DM,A=[];
  const wrap=(t,font,w)=>{m.font=font;const out=[];for(const par of String(t==null?"":t).split("\n")){let l="";for(let x of par.split(/\s+/)){while(m.measureText(x).width>w&&x.length>1){let n=x.length;while(n>1&&m.measureText(x.slice(0,n)).width>w)n--;if(l){out.push(l);l=""}out.push(x.slice(0,n));x=x.slice(n)}const q=l?l+" "+x:x;if(m.measureText(q).width>w&&l){out.push(l);l=x}else l=q}out.push(l)}return out};
  const put=(c,t,x,y,font,color,right)=>{c.font=font;c.fillStyle=color;c.textAlign=right?"right":"left";c.fillText(t,x,y)};
  const fit=(t,font,size,w)=>{let s=size;while(s>14){m.font=font(s);if(m.measureText(t).width<=w)break;s--}return font(s)};
  for(const b of doc.blocks){
    if(b.h)A.push({h:78,keep:1,d:(c,y)=>{put(c,b.h,DM,y+56,F(700,30,1),"#001A70")}});
    if(b.text){const f=F(400,b.mute?20:25),L=wrap(b.text,f,IW),lh=b.mute?29:38;A.push({h:L.length*lh+22,d:(c,y)=>L.forEach((t,i)=>put(c,t,DM,y+lh*(i+1),f,b.mute?"#5A6282":"#12172B"))})}
    if(b.kpi){const n=b.kpi.length,g=16,w=(IW-g*(n-1))/n;A.push({h:148,d:(c,y)=>b.kpi.forEach(([l,v,t],i)=>{const x=DM+i*(w+g);c.fillStyle="#F2F4FA";c.fillRect(x,y+16,w,116);c.fillStyle=t==="bad"?"#F01010":t==="ok"?"#0B7A43":"#0050F0";c.fillRect(x,y+16,w,5);put(c,v,x+18,y+72,fit(v,s=>F(700,s,1),32,w-36),t==="bad"?"#C40C0C":"#001A70");put(c,l,x+18,y+108,fit(l,s=>F(400,s),19,w-36),"#5A6282")})})}
    if(b.facts)for(const [k,v] of b.facts){const L=wrap(v,F(600,24),IW-320);A.push({h:L.length*34+22,d:(c,y)=>{put(c,k,DM,y+36,F(400,22),"#5A6282");L.forEach((t,i)=>put(c,t,DM+320,y+36+34*i,F(600,24),"#12172B"));c.fillStyle="#D4DAEB";c.fillRect(DM,y+L.length*34+20,IW,1)}})}
    if(b.sign)A.push({h:230,d:(c,y)=>b.sign.forEach((t,i)=>{const w=(IW-80)/2,x=DM+i*(w+80);c.fillStyle="#12172B";c.fillRect(x,y+170,w,2);put(c,t,x,y+202,F(400,20),"#5A6282")})});
    if(b.hero){const p=b.hero,bg=hex6(p.bg,"#001A70"),im=await loadImg(logoSrc(p));A.push({h:290,d:(c,y)=>{c.fillStyle=bg;c.fillRect(DM,y+20,IW,240);c.fillStyle=hex6(p.accent,"#F01010");c.fillRect(DM,y+260,IW,6);if(im){const k=Math.min(520/im.width,190/im.height);c.drawImage(im,DW/2-im.width*k/2,y+140-im.height*k/2,im.width*k,im.height*k)}else{const f=fit(p.name,s=>F(700,s,1),56,IW-80);c.font=f;c.fillStyle=ink(bg);c.textAlign="center";c.fillText(p.name,DW/2,y+158)}}})}
    if(b.table){
      const {cols,rows,tot,colors}=b.table,xs=[];let x=DM;for(const c of cols){xs.push(x);x+=c[1]*IW}
      const row=(r,font,size,color,extra)=>{const cells=r.map((t,i)=>wrap(t,font,cols[i][1]*IW-22)),n=Math.max(...cells.map(l=>l.length)),lh=size+9,h=n*lh+20;return{h,d:(c,y)=>{extra&&extra(c,y,h);cells.forEach((l,i)=>l.forEach((t,j)=>put(c,t,cols[i][2]?xs[i]+cols[i][1]*IW-10:xs[i]+10,y+10+lh*(j+1)-7,font,color,cols[i][2])))}}};
      const head=Object.assign(row(cols.map(c=>c[0]),F(600,19),19,"#FFFFFF",(c,y,h)=>{c.fillStyle="#001A70";c.fillRect(DM,y,IW,h)}),{keep:1});A.push(head);
      rows.forEach((r,i)=>A.push(Object.assign(row(r,F(400,21),21,"#12172B",(c,y,h)=>{if(i%2){c.fillStyle="#F6F8FD";c.fillRect(DM,y,IW,h)}c.fillStyle="#D4DAEB";c.fillRect(DM,y+h-1,IW,1);if(colors){c.fillStyle=colors[i];c.fillRect(DM,y+6,5,h-12)}}),{head,keep:!!tot&&i===rows.length-1})));
      if(tot){const t=[...tot],lab=t[0];A.push({h:51,head,d:(c,y)=>{c.fillStyle="#001A70";c.fillRect(DM,y,IW,2);put(c,lab,DM+10,y+35,F(700,22),"#001A70");t.forEach((v,i)=>{if(i&&v)put(c,v,xs[i]+cols[i][1]*IW-10,y+35,F(700,22),"#001A70",1)})}})}
    }
  }
  const H1=236,H2=100,FT=90,pages=[];let cur={a:[],y:H1};
  A.forEach((a,i)=>{const need=a.h+(a.keep&&A[i+1]?A[i+1].h+(A[i+1].keep&&A[i+2]?A[i+2].h:0):0);if(paged&&cur.y+need>DH-FT&&cur.a.length){pages.push(cur);cur={a:[],y:H2};if(a.head){cur.a.push([a.head,cur.y]);cur.y+=a.head.h}}cur.a.push([a,cur.y]);cur.y+=a.h});
  pages.push(cur);
  const who=`Emitido el ${longDate(iso(new Date()))} por ${S.me.name}`;
  return pages.map((p,n)=>{
    const h=paged?DH:Math.ceil(p.y+FT+20),k=Math.min(paged?1.5:1.6,Math.sqrt(15e6/(DW*h)),16000/h),cv=document.createElement("canvas");cv.width=Math.round(DW*k);cv.height=Math.round(h*k);const c=cv.getContext("2d");c.scale(k,k);
    c.fillStyle="#fff";c.fillRect(0,0,DW,h);const hh=n?70:206;c.fillStyle="#000";c.fillRect(0,0,DW,hh);c.fillStyle="#0050F0";c.fillRect(0,hh,DW*.72,8);c.fillStyle="#F01010";c.fillRect(DW*.72,hh,DW*.28,8);
    if(logo){const lw=n?120:270,lh=lw*logo.height/logo.width;c.drawImage(logo,DM,hh/2-lh/2,lw,lh)}
    if(n)put(c,doc.title+" · "+doc.sub,DW-DM,44,fit(doc.title+" · "+doc.sub,s=>F(600,s),20,700),"#E9EDFF",1);
    else{put(c,doc.title,DW-DM,doc.tag?86:100,fit(doc.title,s=>F(700,s,1),46,720),"#FFFFFF",1);put(c,doc.sub,DW-DM,doc.tag?126:142,fit(doc.sub,s=>F(400,s),26,720),"#B5C0EA",1);if(doc.tag)put(c,doc.tag,DW-DM,162,F(600,21),"#6FA0FF",1)}
    p.a.forEach(([a,y])=>a.d(c,y));
    c.fillStyle="#D4DAEB";c.fillRect(DM,h-66,IW,1);put(c,"NEXO Studios · "+who,DM,h-32,F(400,18),"#5A6282");if(paged)put(c,`${n+1} de ${pages.length}`,DW-DM,h-32,F(400,18),"#5A6282",1);
    return cv;
  });
}
const toBlob=(cv,t,q)=>new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error("canvas")),t,q));
async function makePdf(cvs){
  const enc=new TextEncoder(),parts=[],off=[];let len=0;const w=x=>{const b=typeof x==="string"?enc.encode(x):x;parts.push(b);len+=b.length},obj=(n,f)=>{off[n]=len;w(n+" 0 obj\n");f();w("\nendobj\n")};
  w("%PDF-1.4\n");obj(1,()=>w("<</Type/Catalog/Pages 2 0 R>>"));obj(2,()=>w(`<</Type/Pages/Count ${cvs.length}/Kids[${cvs.map((_,i)=>3+3*i+" 0 R").join(" ")}]>>`));
  for(let i=0;i<cvs.length;i++){const n=3+3*i,j=new Uint8Array(await(await toBlob(cvs[i],"image/jpeg",.92)).arrayBuffer()),s="q 595.28 0 0 841.89 0 0 cm /I Do Q";
    obj(n,()=>w(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 595.28 841.89]/Resources<</XObject<</I ${n+2} 0 R>>>>/Contents ${n+1} 0 R>>`));obj(n+1,()=>w(`<</Length ${s.length}>>stream\n${s}\nendstream`));
    obj(n+2,()=>{w(`<</Type/XObject/Subtype/Image/Width ${cvs[i].width}/Height ${cvs[i].height}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${j.length}>>stream\n`);w(j);w("\nendstream")})}
  const x=len;w(`xref\n0 ${off.length}\n0000000000 65535 f \n${off.slice(1).map(o=>String(o).padStart(10,"0")+" 00000 n \n").join("")}trailer\n<</Size ${off.length}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`);
  return new Blob(parts,{type:"application/pdf"});
}
async function deliver(blob,name){
  const file=new File([blob],name,{type:blob.type});
  // En el celular se abre el menú de compartir (WhatsApp, Archivos, Fotos); en la computadora se descarga
  if(matchMedia("(pointer:coarse)").matches&&navigator.canShare&&navigator.canShare({files:[file]}))try{await navigator.share({files:[file]});return}catch(e){if(e&&e.name==="AbortError")return}
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000);toast("Archivo descargado");
}
function bindDoc(root,doc,pdf,img,prev){
  const box=root.querySelector(prev),go=(id,make)=>{const b=root.querySelector(id);b.onclick=async()=>{b.disabled=true;try{const [bl,n]=await make();await deliver(bl,n)}catch(e){toast("No se pudo generar el archivo")}b.disabled=false}};
  // Se dibuja al abrir: así, al tocar el botón, el celular ya puede compartir sin esperar
  const strip=drawDoc(doc,false).then(c=>toBlob(c[0],"image/png")),file=strip.then(()=>drawDoc(doc,true)).then(makePdf);file.catch(()=>{});
  go(pdf,async()=>[await file,doc.file+".pdf"]);go(img,async()=>[await strip,doc.file+".png"]);
  strip.then(b=>{if(!box.isConnected)return;const u=URL.createObjectURL(b),i=new Image();i.alt=doc.title+", "+doc.sub;i.onload=()=>URL.revokeObjectURL(u);i.src=u;box.replaceChildren(i)}).catch(()=>{box.textContent="No se pudo mostrar la vista previa."});
}

// ---------- grilla del mes (perfil lectura) ----------
const clock=m=>pad(Math.floor(m/60)%24)+":"+pad(m%60);
function freeSlots(evs){
  let at=OPEN[0];const out=[];
  evs.filter(e=>e.start&&!e.off).forEach(e=>{const a=mins(e.start),z=Math.min(endMins(e),OPEN[1]);if(a>at)out.push([at,a]);at=Math.max(at,z)});
  if(at<OPEN[1])out.push([at,OPEN[1]]);return out;
}
function viewGrid(){
  const tk=iso(new Date()),first=parse(S.month+"-01"),lead=(first.getDay()+6)%7;
  if(S.day.slice(0,7)!==S.month)S.day=tk.slice(0,7)===S.month?tk:S.month+"-01";
  const on=d=>eventsOn(d).filter(e=>!e.off),name=e=>e._c==="air"?e.title:"Ocupado",col=e=>e._c==="air"?evColor(e):"#6B7494";
  let cells="";
  for(let i=0;i<lead;i++)cells+="<div></div>";
  for(let d=first;iso(d).slice(0,7)===S.month;d=addDays(d,1)){const k=iso(d),evs=on(d),free=sum(freeSlots(evs),s=>s[1]-s[0])/60;
    cells+=`<button class="cell ${k===tk?"today":""} ${k<tk?"past":""}" data-day="${k}" aria-pressed="${k===S.day}" aria-label="${DAYS[d.getDay()]} ${d.getDate()}: ${esc(evs.map(name).join(", ")||"sin programas")}, ${hrs(free)} libres"><b>${d.getDate()}</b>${evs.map(e=>`<span class="tag" style="--c:${col(e)}"><i>${esc(e.start)} </i>${esc(name(e))}</span>`).join("")}${k<tk?"":`<small>${hrs(free)}<i> libres</i></small>`}</button>`}
  const d=parse(S.day),evs=on(d),line=[...evs.filter(e=>e.start).map(e=>[mins(e.start),`<div class="slot" style="--c:${col(e)}"><span class="h">${esc(e.start)} a ${clock(endMins(e))}</span><b>${esc(name(e))}</b></div>`]),...(S.day<tk?[]:freeSlots(evs).map(([a,z])=>[a,`<div class="slot free"><span class="h">${clock(a)} a ${clock(z)}</span><span>Libre · ${hrs((z-a)/60)}</span></div>`]))].sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join("");
  const tbc=evs.filter(e=>!e.start),soon=S.data.programs.filter(p=>p.status==="En proyección").sort((a,b)=>(a.order||99)-(b.order||99));
  return `<div class="head"><h1>Grilla de programas</h1></div>${monthNav()}
  <div class="month"><div class="dow">${["Lun","Mar","Mié","Jue","Vie","Sáb","Dom"].map(x=>`<span>${x}</span>`).join("")}</div><div class="cells">${cells}</div></div>
  <div class="panel" id="dayBox"><h3>${DAYS[d.getDay()]} ${nice(S.day)}</h3>${line||'<div class="ro" style="margin:0">No hubo programas.</div>'}${tbc.length?`<p class="ro" style="margin:10px 0 0">Sale este día, sin horario confirmado: ${esc(tbc.map(name).join(", "))}.</p>`:""}</div>
  <p class="ro" style="margin:10px 0 0">Tocá un día para ver sus horarios libres. El estudio abre todos los días de 8 a 00.</p>
  ${soon.length?`<h2 class="sec">En proyección</h2><div class="crew">${soon.map(p=>`<span>${esc(p.name)} · ${esc(p.day!==""&&p.day!=null?when(p):p.launch||"a confirmar")}</span>`).join("")}</div>`:""}`;
}

// ---------- listas ----------
const LIST={
  projects:{fk:"vertical",sort:(a,b)=>(a.date||"9999").localeCompare(b.date||"9999"),row:p=>({t:p.title,s:[p.client,p.vertical,p.date?nice(p.date):""],r:money(budget(p).total,"ARS"),st:p.budgetStatus,circ:1})},
  sponsors:{fk:"status",sort:(a,b)=>(b.date||"").localeCompare(a.date||""),row:x=>({t:x.brand,s:[pName(x.program),x.gives,x.next],r:/^Prod/.test(x.gives||"")?"Productos":money(x.value,x.currency),st:x.status})},
  ads:{fk:"status",sort:(a,b)=>(b.start||"").localeCompare(a.start||""),row:x=>({t:x.name,s:[x.platform,x.target,x.start?nice(x.start)+(x.end?" al "+nice(x.end):""):""],r:money(x.budget,x.currency),st:x.status})},
  invoices:{fk:"status",sort:(a,b)=>(b.date||"").localeCompare(a.date||""),row:x=>({t:payer(x),s:[payer(x)!==x.concept?x.concept:"",nice(x.date),x.number?"N.º "+x.number:"",x.status==="Facturada"&&x.due?(x.due<iso(new Date())?"venció el ":"vence el ")+nice(x.due):""],r:money(x.amount,x.currency),st:x.status})},
  expenses:{fk:"category",sort:(a,b)=>(b.date||"").localeCompare(a.date||""),row:x=>({t:x.concept,s:[nice(x.date),pName(x.program),x.category,x.paidBy],r:money(x.amount,x.currency),st:x.status})},
  equipment:{fk:"category",sort:(a,b)=>(a.category||"").localeCompare(b.category||"")||(a.name||"").localeCompare(b.name||""),row:x=>({t:(x.qty>1?x.qty+" × ":"")+x.name,s:[x.category,x.sector,x.owner],r:x.valueUSD?money(x.valueUSD,"USD"):"",st:x.status})},
  staff:{fk:"kind",sort:(a,b)=>(a.order||99)-(b.order||99)||(a.name||"").localeCompare(b.name||""),row:x=>{const n=allPrograms().filter(p=>(p.crew||[]).some(c=>c.id===x.id)&&P_VIS.includes(p.status)).map(p=>p.name);return{t:x.name,s:[x.role,n.length?"Asignado a "+n.join(", "):"",x.contact],r:x.rate?money(x.rate,"ARS"):"",st:x.kind}}}
};
function circuit(p){const i=STAGES.indexOf(p.stage);return `<div class="circuit" role="img" aria-label="Etapa: ${esc(p.stage||"")}">${STAGES.slice(0,4).map((s,k)=>`<i class="${k<=i?"on":""}"></i>`).join("")}</div>`}
function viewList(c){
  const sc=SCHEMAS[c],cfg=LIST[c],fv=S.filter[c]||"",field=sc.fields.find(f=>f.k===cfg.fk);
  let items=[...S.data[c]].sort(cfg.sort);if(c==="invoices")items=items.filter(x=>(x.date||"").slice(0,7)===S.month||(["A facturar","Facturada"].includes(x.status)&&(x.date||"").slice(0,7)<S.month));if(fv)items=items.filter(x=>x[cfg.fk]===fv);
  if(S.q){const q=norm(S.q);items=items.filter(x=>norm(Object.values(cfg.row(x)).flat().join(" ")+" "+(x.notes||"")).includes(q))}
  const opts=field.o.filter(o=>S.data[c].some(x=>x[cfg.fk]===o));let extra="";
  if(c==="expenses"&&items.length){const t=cur=>sum(items.filter(x=>(x.currency||"ARS")===cur),x=>x.amount);extra=`<div class="notice">Total de lo que ves: <b>${money(t("ARS"),"ARS")}</b>${t("USD")?` y <b>${money(t("USD"),"USD")}</b>`:""}</div>`}
  if(c==="projects")extra=`<div class="notice"><b>Nexo Produce</b> lo lleva Fabricio y <b>Nexo Social Media</b>, Micaela. Cada proyecto pasa de Dirección a Producción, y de ahí a Técnica.</div>`;
  if(c==="invoices"){const t=st=>dual(items.filter(x=>x.status===st));extra=`${monthNav()}<div class="stats">${INV_ST.map(st=>`<div class="panel"><div class="stat">${t(st)}<small>${{"A facturar":"A facturar","Facturada":"Facturado, sin cobrar","Cobrada":"Cobrado","No se cobra":"No se cobra"}[st]}</small></div></div>`).join("")}</div><div class="actions" style="margin:0 0 14px"><button class="btn ghost" id="genInv">Preparar lo de ${MONTHS[+S.month.slice(5)-1]}</button></div><p class="ro">“Preparar” calcula lo que corresponde cobrarle a cada programa según sus emisiones del mes y su costo del servicio. También ves lo que quedó sin cobrar de meses anteriores.</p>`}
  return `<div class="head"><h1>${MOD[c]}</h1><button class="btn" data-new="${c}">Agregar ${sc.one}</button></div>${extra}
  <input class="search" type="search" placeholder="Buscar" value="${esc(S.q)}" id="q" aria-label="Buscar">
  ${opts.length>1?`<div class="chips"><button class="chip" data-filter="${c}" data-val="" aria-pressed="${!fv}">Todo</button>${opts.map(o=>`<button class="chip" data-filter="${c}" data-val="${esc(o)}" aria-pressed="${fv===o}">${esc(o)}</button>`).join("")}</div>`:""}
  ${items.length?`<div class="list">${items.map(x=>{const r=cfg.row(x);return `<button class="row" data-open="${c}:${esc(x.id)}"><div class="main"><div class="t">${esc(r.t)}</div><div class="s">${esc(r.s.filter(Boolean).join(" · "))}</div>${r.circ?circuit(x):""}</div><div class="r">${esc(r.r)}${r.st?`<small class="${stClass(r.st)}">${esc(r.st)}</small>`:""}</div></button>`}).join("")}</div>`:`<div class="emptybox">${S.data[c].length?"Nada coincide con la búsqueda.":`Todavía no hay nada cargado. Tocá “Agregar ${sc.one}”.`}</div>`}`;
}

// ---------- bind ----------
function bindApp(root){
  const on=(s,f)=>root.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
  on("[data-tab]",b=>{S.tab=b.dataset.tab;S.q="";S.audOld=1;render();window.scrollTo(0,0)});
  on("[data-open]",b=>{const [c,id]=b.dataset.open.split(":");open(c,id)});
  on("[data-ev]",b=>{const [c,id,k]=b.dataset.ev.split(":");c==="air"?openAir(id,k):open(c,id)});
  on("[data-new]",b=>openForm(b.dataset.new,null));
  on("[data-filter]",b=>{S.filter[b.dataset.filter]=b.dataset.val;render()});
  on("[data-seg]",b=>{S.seg=b.dataset.seg;render()});
  on("[data-week]",b=>{const n=+b.dataset.week;S.week=n?addDays(S.week,7*n):mondayOf(new Date());render()});
  on("[data-month]",b=>{S.month=shiftMonth(S.month,+b.dataset.month);S.filter.shifts="";render()});
  on("[data-day]",b=>{S.day=b.dataset.day;render();$("dayBox").scrollIntoView({block:"nearest"})});
  on("[data-wage]",b=>openWage(S.data.staff.find(x=>x.id===b.dataset.wage)));on("[data-fee]",b=>openFee(program(b.dataset.fee)));
  on("[data-pay]",async b=>{b.disabled=true;try{await S.db.collection("shifts").doc(b.dataset.pay).update({status:"Pagada",paidAt:iso(new Date()),updatedBy:S.me.name,updatedAt:Date.now()});toast("Jornada pagada")}catch(x){b.disabled=false;fail(x)}});
  on("#copyLiq",copyLiq);if(S.tab==="audit"&&!S.audBusy&&(!S.aud||S.audOld))loadAudit();on("#genInv",prepareInvoices);if(S.tab==="reports")bindReports(root,on);on("#ratesBtn",openRates);on("#moreBtn",openMore);on("#meBtn",openMore);
  const q=root.querySelector("#q");if(q)q.oninput=()=>{S.q=q.value;const pos=q.selectionStart;render();const n=$("q");n.focus();try{n.setSelectionRange(pos,pos)}catch(e){}};
}
function open(c,id){if(!boss())return;if(c==="programs"){const p=program(id);if(p)openProgram(p);return}const it=S.data[c].find(x=>x.id===id);if(it)c==="sponsors"?openSponsor(it):openForm(c,it)}
function openSheet(html){const d=$("dlg"),sh=$("sheet");S.form=null;sh.innerHTML=html;if(!d.open)d.showModal();sh.scrollTop=0;d.onclick=e=>{if(e.target===d&&!S.form)d.close()};return sh}
function closeSheet(){$("dlg").close()}
function fail(e){const c=e&&e.code;toast(c==="permission_denied"||c==="invalid_argument"?"Tu cuenta de Claude no tiene permiso para guardar":c==="quota_exceeded"?"La base llegó a su límite":"No se pudo guardar. Probá de nuevo.")}
function openMore(){
  const sh=openSheet(`<h2>${esc(S.me.name)}</h2><p class="ro" style="margin:-6px 0 14px">${esc(S.me.title||"")}</p><div class="menu">
   ${boss()?Object.keys(MOD).map(m=>`<button data-go="${m}">${MOD[m]}<span>›</span></button>`).join("")+'<button id="mTeam">Usuarios y contraseñas<span>›</span></button>':""}
   <button id="mTheme">Cambiar tema claro / oscuro<span>◐</span></button><button id="mOut" style="color:var(--red)">Cerrar sesión</button></div>`);
  sh.querySelectorAll("[data-go]").forEach(b=>b.onclick=()=>{S.tab=b.dataset.go;S.q="";S.audOld=1;closeSheet();window.scrollTo(0,0)});
  const t=sh.querySelector("#mTeam");if(t)t.onclick=openUsers;
  sh.querySelector("#mTheme").onclick=toggleTheme;sh.querySelector("#mOut").onclick=logout;
}
function openUsers(){
  const L=users(),sh=openSheet(`<h2>Usuarios y contraseñas</h2><div class="list">${L.map((m,i)=>`<button class="row" data-m="${i}"><div class="main"><div class="t">${esc(m.name)}</div><div class="s">${m.profile==="direccion"?"Acceso general":"Solo la grilla del mes y los horarios libres"}</div></div></button>`).join("")}</div>
  <p class="ro" style="margin:12px 0 0">${WEB?"Al cambiar una contraseña se cierran las sesiones abiertas de esa persona.":`Dirección tiene que tener el link compartido como Editor. Los demás, como Lector: así la base no les entrega presupuestos, jornadas ni gastos.`}</p>
  <div class="actions"><button class="btn ghost" id="add">Agregar usuario</button><div class="grow"></div><button class="btn ghost" id="x">Cerrar</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;sh.querySelector("#add").onclick=()=>openUser(null);
  sh.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>openUser(L[+b.dataset.m]));
}
function openUser(m){
  const v=m||{},self=m&&m.id===S.me.id&&m._c===S.me._c;
  const sh=openSheet(`<h2>${m?esc(m.name):"Nuevo usuario"}</h2><form class="form"><label class="full" for="un">Nombre completo (es el usuario)<input id="un" value="${esc(v.name||"")}"></label><label class="full" for="ut">Cargo<input id="ut" value="${esc(v.title||"")}"></label>
  ${m?"":`<label class="full" for="up">Acceso<select id="up"><option value="guests">Solo la grilla del mes y los horarios libres</option><option value="team">General, a todo</option></select></label>`}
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
// Plantillas: el mismo formulario, con lo propio de cada modalidad ya elegido
const TPL={"Cliente":["Cliente de Nexo","El programa es de un cliente que paga el servicio del estudio."],"Coproducción":["Coproducción de Nexo","Lo hacen Nexo y un socio: se anota el reparto acordado."],"Directo Nexo":["Programa propio de Nexo","Lo produce Nexo."]};
function pickTemplate(){
  const sh=openSheet(`<h2>Programa nuevo</h2><p class="ro" style="margin:-6px 0 12px">Elegí la plantilla.</p><div class="list">${Object.entries(TPL).map(([k,[t,d]])=>`<button class="row" data-tpl="${k}"><div class="main"><div class="t">${t}</div><div class="s">${d}</div></div></button>`).join("")}</div><div class="actions"><div class="grow"></div><button class="btn ghost" id="x">Cancelar</button></div>`);
  sh.querySelector("#x").onclick=closeSheet;sh.querySelectorAll("[data-tpl]").forEach(b=>b.onclick=()=>openForm("programs",null,{model:b.dataset.tpl,crew:S.data.staff.filter(x=>["nestor-mago","larry-aguilar"].includes(x.id)).map(x=>({id:x.id,name:x.name})),_unit:b.dataset.tpl==="Cliente"?"hora":"mes"}));
}
function openForm(c,item,draft){
  if(c==="programs"&&!item&&!draft)return pickTemplate();
  const sc=SCHEMAS[c],v=Object.assign({},item||DEFAULTS[c](),draft||{});let logo=v.logo||"";
  if(c==="programs"&&item&&!draft){const ym=feeMonth(item),r=feeRow(item.id,ym);Object.assign(v,{notes:(S.data.programs_notes.find(x=>x.id===item.id)||{}).text||"",_fee:r?r.rate:null,_unit:r?r.unit:"hora",_cost:costOf(item.id,ym)||null,_prod:prodOf(item.id,ym)||null,freq:v.freq||"Semanal",hours:v.start&&v.end?(endMins(v)-mins(v.start))/60:v.hours})}
  const field=f=>{
    const val=v[f.k]==null?"":v[f.k],id="f_"+f.k,cl=f.full?"full":"";
    if(f.t==="budget"||f.t==="calc")return `<div class="budget" id="calc"></div>`;
    if(f.t==="checks"){const o=val||{};return `<fieldset class="full"><legend>${esc(f.l)}</legend>${f.o.map(([k,l])=>`<label class="ck"><input type="checkbox" name="${f.k}.${k}" ${o[k]?"checked":""}>${esc(l)}</label>`).join("")}</fieldset>`}
    if(f.t==="crew"){const on=(val||[]).map(x=>x.id);return `<fieldset class="full"><legend>${esc(f.l)}</legend>${[...S.data.staff].filter(s=>s.kind!=="Inversor").sort(LIST.staff.sort).map(s=>`<label class="ck"><input type="checkbox" name="crew" value="${esc(s.id)}" ${on.includes(s.id)?"checked":""}>${esc(s.name)}${s.role?" · "+esc(s.role):""}</label>`).join("")}</fieldset>`}
    if(f.t==="logo")return `<label class="full" for="${id}">Logo (si no hay, se muestra el nombre)<input type="file" id="${id}" accept="image/*"></label>`;
    let input;
    if(f.t==="select"||f.t==="program"||f.t==="person"||f.t==="sponsor"){
      let o=f.o,ol=f.ol,blank=f.blank;
      if(f.t==="program"){const P=allPrograms().filter(p=>p.status!=="Archivado"||p.id===val);o=P.map(p=>p.id);ol=Object.fromEntries(P.map(p=>[p.id,p.name]));blank=1}
      if(f.t==="sponsor"){const P=[...S.data.sponsors].sort((a,b)=>a.brand.localeCompare(b.brand));o=P.map(p=>p.id);ol=Object.fromEntries(P.map(p=>[p.id,p.brand]));blank=1}
      if(f.t==="person"){const P=[...S.data.staff].sort(LIST.staff.sort);o=P.map(p=>p.id);ol=Object.fromEntries(P.map(p=>[p.id,p.name]));blank=1}
      input=`<select id="${id}" name="${f.k}">${blank?'<option value="">—</option>':""}${o.map(x=>`<option value="${esc(x)}" ${String(val)===x?"selected":""}>${esc(ol?ol[x]:x)}</option>`).join("")}${val!==""&&!o.includes(String(val))?`<option value="${esc(val)}" selected>${esc(val)}</option>`:""}</select>`}
    else if(f.t==="textarea")input=`<textarea id="${id}" name="${f.k}">${esc(val)}</textarea>`;
    else input=`<input id="${id}" name="${f.k}" type="${f.t}" value="${esc(f.t==="color"?hex6(val,"#001A70"):val)}" ${f.ph?`placeholder="${esc(f.ph)}"`:""} ${f.t==="number"?'inputmode="decimal" step="any" min="0"':""}>`;
    return `<label class="${cl}" for="${id}">${esc(f.l)}${input}</label>`;
  };
  const sh=openSheet(`<h2>${item?esc(item.title||item.name||item.brand||item.concept||item.what||staffName(item.person)||sc.one):(["partida","jornada","pauta","persona","factura","entrega"].includes(sc.one)?"Nueva ":"Nuevo ")+sc.one}</h2>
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
  if(c==="programs"){
    const E=form.elements,len=()=>E.start.value&&E.end.value?(endMins({start:E.start.value,end:E.end.value})-mins(E.start.value))/60:0,setEnd=()=>{const h=Number(E.hours.value);if(E.start.value&&h>0&&h<24)E.end.value=clock(mins(E.start.value)+Math.round(h*60))};
    E.hours.onchange=setEnd;E.start.onchange=setEnd;E.end.onchange=()=>{if(len())E.hours.value=len()};
    E.from.onchange=()=>{if(E.from.value)E.day.value=String(parse(E.from.value).getDay())};
  }
  const lf=sh.querySelector("#f_logo");if(lf)lf.onchange=async()=>{if(!lf.files[0])return;try{logo=await shrinkLogo(lf.files[0]);toast("Logo listo. Guardá para aplicarlo.")}catch(e){toast("No se pudo leer esa imagen")}};
  sh.querySelector("#cancel").onclick=closeSheet;
  const save=async(extra,btn,msg)=>{
    const d=Object.assign(collect(),extra||{}),miss=sc.fields.find(f=>f.req&&(d[f.k]===""||d[f.k]==null));if(miss)return toast("Falta completar: "+miss.l);
    if(c==="programs"){
      if(!item&&!d.hours)return toast("Falta completar: Horas por programa");
      if(["Quincenal","Mensual"].includes(d.freq)&&d.day!==""&&!d.from)return toast("Para la frecuencia "+d.freq.toLowerCase()+" hace falta la primera emisión");
      if(d.from&&d.day!==""&&parse(d.from).getDay()!==Number(d.day))return toast("La primera emisión no cae "+DAYS[d.day].toLowerCase());
    }
    if(d.start&&d.end&&d.start===d.end)return toast("El inicio y el fin no pueden ser iguales");
    if(c==="projects"&&d.budgetStatus==="Aprobado"&&!d.approvedBy&&!(item&&item.budgetStatus==="Aprobado")){d.approvedBy=S.me.name;d.approvedAt=Date.now()}
    if((c==="shifts"&&d.status==="Pagada"||c==="invoices"&&d.status==="Cobrada")&&!d.paidAt)d.paidAt=iso(new Date());
    const keep=item?Object.assign({},item):{createdAt:Date.now(),createdBy:S.me.name};delete keep.id;
    const out=Object.assign(keep,d,{updatedAt:Date.now(),updatedBy:S.me.name});btn.disabled=true;
    try{
      if(c==="programs"){
        const notes=out.notes,fee=out._fee,unit=out._unit,cost=out._cost,prod=out._prod;for(const k of ["notes","_fee","_unit","_cost","_prod"])delete out[k];const ref=item?item.id:S.db.collection("programs").doc().id,was=!!item&&item.status==="Al aire",now=out.status==="Al aire",tk=iso(new Date());
        if(!item)out.order=50;if(now)out.to="";else if(was)out.to=tk;
        await putProgram(ref,out);
        const fd=feeDoc(ref),fm=feeMonth(out),list=withRow(fd.list,fm,fee,unit),costs=withRow(fd.costs,fm,cost),prods=withRow(fd.prods,fm,prod);
        if(list!==fd.list&&(list.length||fd.list)||costs!==fd.costs&&(costs.length||fd.costs)||prods!==fd.prods&&(prods.length||fd.prods))await S.db.collection("programs_rates").doc(ref).set({list,costs,prods,free:!!fd.free&&!fee,note:fd.note||"",updatedBy:S.me.name,updatedAt:Date.now()});
        if(was!==now)await S.db.collection("moves").add(moveData(Object.assign({id:ref},out),now?"Alta":"Baja",now?out.from||tk:tk,"",fee));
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
  S.audOld=1;if($("dlg").open)return;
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
    else if(first&&sid){const m=users().find(u=>u._c+"/"+u.id===sid);if(m){S.me=m;if(boss())subscribeAdmin();else sub("events")}}
    first=false;S.dbState="ready";
  };
  ["team","guests"].forEach(c=>sub(c,auth));sub("programs");
}
const hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(()=>({tab:S.tab,month:S.month,form:S.form&&S.form.c?{c:S.form.c,id:S.form.id,data:S.form.collect()}:null}));
if(hot&&hot.ready)hot.ready(start);else start(hot&&hot.data);
})();
