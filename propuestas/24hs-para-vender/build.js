// Genera propuesta.html y el PDF. Uso: node build.js
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const K='#08060f',C='#22e6ff',R='#ff3dbb',Y='#ffd83d',Z='#ff3b3b',W='#ffffff';
// Tubo de neón vectorial: capas translúcidas, color y núcleo blanco
const neon=(d,c,w=12)=>[[5,.06],[3.4,.09],[2.2,.18]].map(([m,o])=>`<path d="${d}" stroke="${c}" stroke-width="${w*m}" opacity="${o}"/>`).join('')+`<path d="${d}" stroke="${c}" stroke-width="${w}"/><path d="${d}" stroke="#fff" stroke-width="${w*.3}" opacity=".9"/>`;
const svg=(vb,inner,st='')=>`<svg viewBox="${vb}" style="${st}" fill="none" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`;
const line=(d,c=K,w=10)=>`<path d="${d}" stroke="${c}" stroke-width="${w}"/>`;
// Números de 7 segmentos con los apagados visibles
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
const POS={a:[12,0,1],g:[12,48,1],d:[12,96,1],f:[0,6,0],b:[56,6,0],e:[0,54,0],c:[56,54,0]};
const seg=(t,c,h,off='rgba(255,255,255,.07)')=>{let x=0,o='';for(const ch of t){if(ch===':'){o+=`<rect x="${x+2}" y="32" width="11" height="11" fill="${c}"/><rect x="${x+2}" y="68" width="11" height="11" fill="${c}"/>`;x+=30;continue}
 for(const k in POS){const[a,b,hz]=POS[k],on=SEG[ch].includes(k);const px=x+a,py=b;const pts=hz?`${px},${py+6} ${px+6},${py} ${px+44},${py} ${px+50},${py+6} ${px+44},${py+12} ${px+6},${py+12}`:`${px+6},${py+2} ${px+12},${py+8} ${px+12},${py+42} ${px+6},${py+48} ${px},${py+42} ${px},${py+8}`;o+=`<polygon points="${pts}" fill="${on?c:off}"/>`}x+=86}
 return `<svg viewBox="0 0 ${x-14} 110" style="height:${h}px;display:block">${o}</svg>`};
const pt=(cx,cy,r,h)=>{const a=(h/24)*2*Math.PI-Math.PI/2;return[cx+r*Math.cos(a),cy+r*Math.sin(a)].map(n=>+n.toFixed(1))};
const ring=(cx,cy,r1,r2,lit,on,off,w,glow)=>Array.from({length:24},(_,i)=>{const a=pt(cx,cy,r1,i+.5),b=pt(cx,cy,r2,i+.5),d=`M${a}L${b}`;const c=typeof on==='function'?on(i):on;return i<lit?(glow?neon(d,c,w):line(d,c,w)):line(d,off,w)}).join('');
const D2='M70 118A78 78 0 1 1 212 158L70 330H232',D4='M392 330V46L262 236H440';
const mark=(c,sz)=>svg('0 0 100 100',ring(50,50,35,46,24,c,'',5)+`<g transform="translate(24.5 30) scale(.102)">${line(D2,c,52)}${line(D4,c,52)}</g>`,`width:${sz}px;height:${sz}px`);
const ICON={
 auto:'M10 92V70Q10 60 22 58L42 54L60 30Q64 24 74 24H122Q130 24 136 30L156 54L178 58Q190 60 190 72V92H170M130 92H72M30 92H10M52 54H148M98 26V54M72 92A20 20 0 1 1 32 92A20 20 0 1 1 72 92M170 92A20 20 0 1 1 130 92A20 20 0 1 1 170 92',
 depto:'M40 116V14H116V116M116 48H164V116M20 116H182M62 36H70M88 36H96M62 60H70M88 60H96M62 84H70M88 84H96M138 70H144M138 92H144',
 electro:'M52 8H148V116H52ZM52 34H148M66 21H82M126 21H134M128 75A28 28 0 1 1 72 75A28 28 0 1 1 128 75M80 78Q90 68 100 77T120 74',
 hogar:'M36 58V38Q36 22 52 22H148Q164 22 164 38V58M36 58Q18 56 18 72V100H182V72Q182 56 164 58Q152 60 152 74V78H48V74Q48 60 36 58M32 100V114M168 100V114M100 22V78',
 recre:'M82 84A32 32 0 1 1 18 84A32 32 0 1 1 82 84M182 84A32 32 0 1 1 118 84A32 32 0 1 1 182 84M50 84L74 38H128L96 84H50M74 38L96 84M150 84L124 22H140M62 32H84'};
const ic=(k,c=K,w=8,sz=190)=>svg('0 -4 200 128',line(ICON[k],c,w),`width:${sz}px`);
const head=(n,c,off)=>`<header>${mark(c,92)}${seg(String(24-2*n).padStart(2,'0')+':00',c,46,off)}</header>`;
const page=(n,bg,fg,body,cls='')=>`<section class="${cls}" style="background:${bg};color:${fg}">${n==null?'':head(n,fg===K?K:(cls.includes('pk')?R:C),fg===K?'rgba(0,0,0,.09)':undefined)}${body}</section>`;
const P=[];
// 1 Portada
P.push(page(null,K,W,`<div class="cov"><img src="img/nexo.png" style="width:250px"><div>${seg('24:00',C,46)}</div></div>
<div style="margin:0 -84px">${svg('0 0 1080 1010',ring(540,505,400,470,24,i=>i<18?C:i<22?Y:Z,'',15,1)+`<g transform="translate(174 190) scale(1.44 1.66)">${neon(D2,R,20)}${neon(D4,R,20)}</g>`,'width:1080px;display:block')}</div>
<div><h1 class="xl">HS PARA<br>VENDER</h1><p class="lead" style="margin-top:26px">Cinco vendedores. Un reloj cada uno.<br>El que vende, sigue en juego.</p></div>
<div class="foot"><span>Una idea original de <b>Fabricio Ortega</b></span><span>Produce <b>Nexo Studios</b></span></div>`,'cover'));
// 2 Idea
P.push(page(1,R,K,`<h1 style="font-size:112px">Vender es la única forma de ganar tiempo.</h1>
<p class="lead" style="font-size:44px">Un reality de ventas en vivo, de 24 horas corridas, cada quince días desde Buenos Aires. Autos, departamentos, hogar, electrodomésticos y recreación compiten por el mismo premio.</p>
<div class="rows">${[['El público','mira una competencia y compra ofertas reales desde el celular.'],['El vendedor','cobra comisión por cada venta y juega por viajes y cruceros.'],['La marca','tiene una vidriera de 24 horas y ve qué vendió.'],['Nexo','produce, comparte el volumen de ventas y desarrolla el formato.']].map(a=>`<div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('')}</div>`));
// 3 Mecánica
P.push(page(2,K,W,`<h1>Arrancás con 4 horas. Te faltan 20.</h1>
<div><div class="bar">${Array.from({length:24},(_,i)=>`<i style="background:${i<4?C:'#241d3d'}"></i>`).join('')}</div><div class="cap"><span style="color:${C}">4 h de regalo</span><span>20 h que se ganan vendiendo</span></div></div>
<p class="lead">El reloj baja siempre. Cada rubro tiene su propia meta, así un departamento y una licuadora juegan parejo: <b>cada 1% de la meta suma 12 minutos.</b></p>
<div class="sales">${[['auto','1 auto','de una meta de 4','5 h'],['depto','1 reserva firmada','25 de 100 puntos','5 h'],['electro','Combo de $2 millones','de una meta de $40 millones','1 h'],['recre','Bicicleta de $1 millón','de una meta de $20 millones','1 h'],['hogar','Pedido de $500.000','de una meta de $20 millones','30 min']].map(a=>`<div>${ic(a[0],R,7,120)}<p><b>${a[1]}</b><small>${a[2]}</small></p><strong>+${a[3]}</strong></div>`).join('')}</div>
<small class="note">Metas de ejemplo. El tiempo se acredita con el pago o la seña confirmados.</small>`));
// 4 Gastar / Zona Cero
P.push(page(3,K,W,`<h1>El tiempo también se gasta.</h1>
<div class="rows l">${[['Comprar pantalla','15 minutos de reloj pagan 5 minutos en la cámara principal.'],['Apostar en un duelo','Dos vendedores ponen el mismo tiempo. Se lo lleva quien venda primero.'],['Hacer alianzas','Se puede regalar o prestar tiempo. Y también traicionar.']].map(a=>`<div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('')}</div>
<div class="zero">${seg('00:00:00',K,176,'rgba(0,0,0,.1)')}<h2>Zona Cero</h2><p>El reloj se apagó y el puesto se pone rojo. Quedan 30 minutos para cerrar una venta.</p><div class="two"><p><b>Vende</b>Vuelve al juego con 1 hora.</p><p><b>No vende</b>Pierde el premio, pero sigue vendiendo y cobrando su comisión.</p></div></div>`,'z'));
// 5 Quincena
const days=['Lu','Ma','Mi','Ju','Vi','Sá','Do'];const typ=d=>d<=4?0:d===5?1:d<=11?2:d<=13?3:4;
P.push(page(4,C,K,`<h1>El stock llega una semana antes.</h1>
<p class="lead">Cada edición ocupa 14 días. El vivo tiene que arrancar con interesados ya anotados.</p>
<div class="cal">${days.map(d=>`<em>${d}</em>`).join('')}${Array.from({length:14},(_,i)=>`<div class="t${typ(i+1)}">${i+1}</div>`).join('')}</div>
<div class="rows">${[['Días 1 a 4','Acuerdos, precios y ofertas con cada marca.'],['Día 5','Llega el stock a manos de los vendedores.'],['Días 6 a 11','Previa en redes: contenido, contactos y visitas agendadas.'],['Días 12 y 13','24 horas de vivo, de viernes a sábado.'],['Después','Entregas y cambios. Premios y comisiones se pagan al vencer el plazo de arrepentimiento.']].map(a=>`<div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('')}</div>`));
// 6 24 horas
const B=[[0,3,'21:00','Largada','Metas y relojes en marcha',R],[3,9,'00:00','Madrugada','Ofertas ocultas y remates',C],[9,13,'06:00','Balance','Posiciones y ofertas nuevas',Y],[13,17,'10:00','A la calle','Visitas y pruebas de manejo',R],[17,20,'14:00','Duelos','Tiempo contra tiempo',C],[20,22,'17:00','Mercado del tiempo','Se compra pantalla',Y],[22,24,'19:00','Cuenta regresiva','Cada venta suma doble',Z]];
const arc=(a,b,r,c)=>{const p=pt(500,400,r,a+.14),q=pt(500,400,r,b-.14);return neon(`M${p}A${r} ${r} 0 0 1 ${q}`,c,22)};
P.push(page(5,K,W,`<h1>Viernes 21 h a sábado 21 h.</h1>
<div style="margin:0">${svg('0 15 1000 775',B.map(b=>arc(b[0],b[1],290,b[5])).join('')+B.map(b=>{const[x,y]=pt(500,400,365,b[0]);return`<text x="${x}" y="${y+11}" fill="#fff" font-size="32" font-weight="700" text-anchor="${Math.abs(x-500)<20?'middle':x>500?'start':'end'}" ${x>500?'dx="-28"':x<480?'dx="28"':''}>${b[2]}</text>`}).join('')+`<g transform="translate(369 265) scale(.51 .72)">${neon(D2,R,20)}${neon(D4,R,20)}</g>`,'width:912px;display:block')}</div>
<div class="grid24">${B.map(b=>`<div><b style="color:${b[5]}">${b[2]}</b><b>${b[3]}</b><span>${b[4]}</span></div>`).join('')}<div><b style="color:${Z}">21:00</b><b>Reloj en cero</b><span>Ganador provisorio</span></div></div>
<small class="note">Nadie trabaja 24 horas seguidas: cada puesto tiene titular y relevo, con 6 horas de descanso.</small>`));
// 7 Vendedores
P.push(page(6,Y,K,`<h1>Vendedores de oficio, no influencers.</h1>
<p class="lead">El casting tiene una sola prueba: vender algo en vivo en cinco minutos.</p>
<div class="rub">${[['auto','Autos','Seña en vivo y turno para firmar'],['depto','Departamentos','Visitas y reservas, con inmobiliaria matriculada'],['electro','Electrodomésticos','Compra directa'],['hogar','Hogar','Compra directa'],['recre','Recreación','Bicicletas, camping y deportes']].map(a=>`<div>${ic(a[0],K,8,170)}<p><b>${a[1]}</b><span>${a[2]}</span></p></div>`).join('')}</div>
<p class="lead"><b>Cada uno juega con sus redes conectadas.</b> Transmite desde su cuenta, con enlace, QR y código propios. Cada venta queda a su nombre.</p>`));
// 8 Premios
const ship='M150 470H850L770 600Q760 616 740 616H270Q246 616 234 598ZM230 470V400H760L790 470M290 400V336H690L716 400M350 336V280H620L644 336M430 280L440 210H500L496 280M540 280L548 224H600L598 280';
P.push(page(7,K,W,`<h1>Se juega por el mundo.</h1>
<div style="margin:0 -84px">${svg('0 150 1000 560',neon('M290 435H306M370 435H386M450 435H466M530 435H546M610 435H626M690 435H706M340 368H356M420 368H436M500 368H516M580 368H596M650 368H664',Y,8)+neon(ship,R,11)+neon('M40 650Q90 618 140 650T240 650T340 650T440 650T540 650T640 650T740 650T840 650T960 650',C,10)+neon('M120 690Q170 662 220 690T320 690T420 690T520 690T620 690T720 690T880 690',C,6)+neon('M800 210A44 44 0 1 0 856 262A52 52 0 0 1 800 210',Y,8),'width:1080px;display:block')}</div>
<div class="priz">${[['Campeón de la temporada','Viaje al exterior para dos'],['Segundo de la temporada','Crucero para dos'],['Ganador de cada edición','Dinero o escapada en el país'],['Mejor remontada, vota el público','Horas extra para la próxima'],['Cada venta','Comisión según el rubro']].map((a,i)=>`<div class="${i<2?'big':''}"><span>${a[0]}</span><b>${a[1]}</b></div>`).join('')}</div>
<small class="note">Premios propuestos. Una temporada son seis ediciones, y el tiempo se acumula de una a otra.</small>`,'pk'));
// 9 Pantalla
const cl=(n,t,c)=>`<div style="border-color:${c}"><span>${n}</span>${seg(t,c,36)}</div>`;
P.push(page(8,'#150f2b',W,`<h1>El reloj es el protagonista.</h1>
<div class="tv"><div class="top"><b style="color:${R}">24 HS PARA VENDER</b>${seg('06:42:10',C,42)}</div><div class="mid"><div class="cam">${ic('recre',C,5,420)}</div><div class="of"><b style="color:${R}">Oferta al aire</b><span>Bicicleta rodado 29</span><strong>$1.000.000</strong><em>Suma 1 h</em><div class="qr">QR de compra</div></div></div><div class="cls">${cl('Autos','09:14',C)+cl('Deptos.','07:51',C)+cl('Electro','04:20',Y)+cl('Hogar','02:36',Y)+cl('Recreación','00:12',Z)}</div></div>
<p class="lead"><b style="color:${C}">Cian</b> con margen, <b style="color:${Y}">amarillo</b> en riesgo y <b style="color:#ff6b6b">rojo</b> cuando falta menos de una hora. El mismo código enciende el piso: un reloj de luz sobre cada vendedor.</p>
<div class="rows l">${[['YouTube','Señal principal. Se ve en la tele y se encuentra en buscadores.'],['Kick','En simultáneo, para el público joven.'],['Twitch','Segunda etapa.'],['Instagram y TikTok','Las cuentas de los vendedores, con vivos y clips todo el día.']].map(a=>`<div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('')}</div>`));
// 10 Marcas
P.push(page(9,R,K,`<h1>La marca no pauta: compite.</h1>
<div class="slots"><div class="s1"><b>Sponsor principal</b><span>Dueño del reloj general: está en pantalla las 24 horas.</span></div><div><b>Sponsor de rubro</b><span>Un puesto, un vendedor y su reloj, sin competencia del mismo rubro.</span></div><div><b>Sponsor de premio</b><span>Viajes, cruceros y escapadas por canje.</span></div></div>
<h2>Cómo circula la venta</h2>
<ol>${['La marca pone stock, precio y garantía.','El vendedor ofrece y cierra con su código.','La marca factura y entrega.','Vendedor y Nexo cobran su comisión por lo vendido.'].map(x=>`<li>${x}</li>`).join('')}</ol>
<p class="lead">En departamentos, la inmobiliaria cierra la operación y Nexo cobra una tarifa por publicidad.</p>`));
// 11 Marca
P.push(page(10,K,W,`<h1>Una marca hecha de tiempo.</h1>
<div class="bk"><div style="background:#150f2b">${svg('0 0 500 380',`<g transform="translate(-5 5)">${neon(D2,R,20)}${neon(D4,R,20)}</g>`,'width:360px')}</div><div style="background:${Y}">${mark(K,300)}</div></div>
<p class="lead">24 marcas, una por hora, alrededor de un número de neón. El anillo se vacía a medida que pasa el vivo.</p>
<div class="ringrow">${[[24,C],[16,C],[8,Y],[2,Z]].map(([n,c])=>`<div>${svg('0 0 100 100',ring(50,50,32,45,n,c,'#241d3d',5),'width:180px')}<span>${n} h</span></div>`).join('')}</div>
<div class="sw">${[[R,'Neón','#FF3DBB'],[C,'Margen','#22E6FF'],[Y,'Riesgo','#FFD83D'],[Z,'Cero','#FF3B3B'],['#150f2b','Noche','#150F2B']].map(a=>`<div><i style="background:${a[0]}"></i><b>${a[1]}</b><span>${a[2]}</span></div>`).join('')}</div>
<div class="ty"><strong>Vendé, o se te acaba el tiempo.</strong><span>Archivo Expanded Black para títulos, Archivo para textos y números de siete segmentos para todo lo que corre.</span></div>`,'pk'));
// 12 Exportar + camino
P.push(page(11,C,K,`<h1>Nace en Buenos Aires.<br>Se vende afuera.</h1>
<p class="lead">Se exporta un paquete listo para producir: reglamento, gráfica, sistema de relojes y asesoría en la primera edición. Primeros mercados sugeridos: Uruguay, Chile, México y España.</p>
<h2>Camino al piloto, 2027</h2>
<div class="rows">${[['22 de enero','Acuerdo de autoría firmado y marca en trámite.'],['26 de febrero','Cinco marcas y sponsor principal confirmados.'],['13 de marzo','Ensayo de 4 horas con dos rubros.'],['9 de abril','Piloto de 24 horas.'],['23 de abril','Arranca la temporada: seis ediciones quincenales.']].map(a=>`<div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('')}</div>
<small class="note" style="color:${K}">Fechas tentativas, sujetas a la firma de marcas y sponsor.</small>`));
// 13 Contratapa
P.push(page(null,K,W,`<div style="margin:120px auto 0">${seg('00:00:00',Z,176)}</div><h1 class="xl" style="font-size:112px">Se acabó el tiempo. ¿Vendemos?</h1>
<div><img src="img/nexo.png" style="width:420px;margin-bottom:44px"><p class="lead"><b>@nexo.studios.ar</b><br>www.nexostudios.com.ar<br>Hipólito Yrigoyen 4716, San Martín, Buenos Aires</p></div>
<div class="foot"><span><b>24 hs para vender</b></span><span>Idea original de <b>Fabricio Ortega</b></span></div>`,'cover'));
const css=`@font-face{font-family:A;src:url(fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
@page{size:1080px 1920px;margin:0}*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact}body{font:400 33px/1.36 A;width:1080px}
section{width:1080px;height:1920px;padding:70px 84px 84px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;break-after:page}section:last-child{break-after:auto}
header{display:flex;justify-content:space-between;align-items:center}b,strong{font-weight:800}
h1{font-weight:900;font-stretch:125%;font-size:88px;line-height:1.0;letter-spacing:-.03em;text-wrap:balance}h1.xl{font-size:150px;line-height:.92}h2{font-weight:900;font-stretch:125%;font-size:50px;letter-spacing:-.02em}
.lead{font-size:39px;line-height:1.34}.note{font-size:27px;color:#b5add2}small{display:block}
.cov,.foot{display:flex;justify-content:space-between;align-items:center}.foot{font-size:30px;border-top:3px solid #3a3160;padding-top:30px}
.rows>div{display:grid;grid-template-columns:300px 1fr;gap:30px;padding:26px 0;border-top:4px solid ${K};font-size:35px;line-height:1.28}.rows.l>div{border-color:#3a3160}.rows b{font-size:36px}
.bar{display:flex;gap:9px}.bar i{flex:1;height:130px;border-radius:7px}.cap{display:flex;justify-content:space-between;font-weight:700;font-size:32px;margin-top:20px}
.sales>div{display:grid;grid-template-columns:120px 1fr auto;gap:34px;align-items:center;padding:20px 0;border-top:3px solid #3a3160}.sales b{font-size:37px}.sales small{color:#b5add2;font-size:28px}.sales strong{font-size:58px;font-stretch:125%;font-weight:900;color:${C}}
.z{padding-bottom:0!important}.zero{background:${Z};color:${K};margin:0 -84px;padding:80px 84px 90px;font-size:37px}.zero h2{font-size:88px;margin:46px 0 16px}.two{display:grid;grid-template-columns:1fr 1fr;gap:44px;margin-top:40px}.two p{border-top:4px solid ${K};padding-top:20px}.two b{display:block;font-size:42px}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}.cal em{font-style:normal;font-weight:700;font-size:30px;text-align:center}.cal div{height:150px;border-radius:12px;border:4px solid ${K};font-size:50px;font-weight:900;font-stretch:125%;padding:12px 16px}.t1{background:${Y}}.t2{background:#9df4ff}.t3{background:${R}}.cal .t4{border-style:dashed}
.grid24{display:grid;gap:0}.grid24>div{display:grid;grid-template-columns:120px 330px 1fr;gap:20px;padding:13px 0;border-top:3px solid #2c2450;font-size:31px;align-items:baseline}
.rub>div{display:grid;grid-template-columns:180px 1fr;gap:50px;align-items:center;border-top:4px solid ${K};padding:22px 0}.rub b{display:block;font-size:48px;font-stretch:125%;font-weight:900;letter-spacing:-.02em}.rub span{font-size:33px}
.priz{display:grid;grid-template-columns:1fr 1fr;gap:18px 40px}.priz div{border-top:3px solid #3a3160;padding-top:16px}.priz span{display:block;color:#c9c2e2;font-size:29px}.priz b{font-size:37px;line-height:1.15;display:block;margin-top:4px}.priz .big b{font-size:54px;font-stretch:115%;font-weight:900;line-height:1.04}.priz .big{border-color:${Y};color:${Y}}.priz div:last-child{grid-column:1/-1}
.tv{background:${K};border:10px solid #000;border-radius:26px;outline:3px solid #4b3f7c;padding:28px;margin:0 -30px;display:grid;gap:22px}.tv .top{display:flex;justify-content:space-between;align-items:center;font-size:36px}.tv .top b{font-weight:900;font-stretch:125%}.mid{display:grid;grid-template-columns:1fr 290px;gap:20px}.cam{background:#1d163a;border-radius:12px;display:grid;place-items:center}.of{border:3px solid ${R};border-radius:12px;padding:20px;font-size:28px;display:grid;gap:8px}.of strong{font-size:42px}.of em{font-style:normal;color:${C};font-weight:700}.qr{border:3px dashed #6b5fa6;border-radius:8px;padding:26px 0;text-align:center;font-size:25px}.cls{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.cls div{border:3px solid;border-radius:12px;padding:14px 8px;display:grid;justify-items:center;gap:10px;font-size:26px}
.slots{display:grid;grid-template-columns:1fr 1fr;gap:20px}.slots div{border:5px solid ${K};border-radius:16px;padding:30px}.slots .s1{grid-column:1/-1;background:${K};color:${W};padding:42px}.slots b{display:block;font-size:42px;margin-bottom:10px}.s1 b{font-size:58px;font-weight:900;font-stretch:120%;color:${Y}}.s1 span{font-size:38px}
ol{list-style-position:inside;font-size:39px;font-weight:600}ol li{padding:18px 0;border-top:4px solid ${K}}
.bk{display:grid;grid-template-columns:1fr 1fr;gap:20px}.bk div{height:400px;border-radius:16px;display:grid;place-items:center}.ringrow{display:flex;justify-content:space-between}.ringrow svg,.ringrow span{display:block}.ringrow div{text-align:center;font-weight:700}
.sw{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;font-size:27px}.sw i{display:block;height:110px;border-radius:12px;border:2px solid #3a3160;margin-bottom:10px}.sw b,.sw span{display:block}.sw span{color:#c9c2e2}
.ty strong{display:block;font-size:56px;font-weight:900;font-stretch:125%;line-height:1.05;letter-spacing:-.02em;margin-bottom:16px}.ty span{color:#c9c2e2;font-size:31px;display:block}`;
fs.writeFileSync(path.join(__dirname,'propuesta.html'),`<!doctype html><html lang="es"><meta charset="utf-8"><title>24 hs para vender</title><style>${css}</style><body>${P.join('\n')}</body></html>`);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'propuesta.html'));await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('section')].map((s,i)=>{const k=[...s.children].map(e=>e.getBoundingClientRect());const gaps=k.slice(1).map((r,j)=>Math.round(r.top-k[j].bottom));return `${i+1}: alto ${s.scrollHeight} ancho ${s.scrollWidth} aire ${gaps}`}).join('\n')));
await p.pdf({path:path.join(__dirname,'24hs-para-vender_Propuesta.pdf'),width:'1080px',height:'1920px',printBackground:true,preferCSSPageSize:true});await b.close()})();
