"""Trilingual page for ARA 1386 (EN default, PT, ES). Ochre cobblestone."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1386 — Historic City Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#713f12,transparent),radial-gradient(820px 520px at 112% 112%,#7c2d12,transparent),#170f05;color:#fdf3e0}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,244,214,.08);border:1px solid rgba(253,230,138,.22);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fde68a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#f59e0b,#d97706);color:#291503}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#e7c07a;max-width:740px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,244,214,.07);border:1px solid rgba(253,230,138,.18);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.cobble{background-image:radial-gradient(ellipse 34px 20px at 20px 16px,rgba(245,158,11,.14) 60%,transparent 62%),radial-gradient(ellipse 34px 20px at 58px 42px,rgba(217,119,6,.12) 60%,transparent 62%);background-size:76px 56px}
.stop{cursor:pointer}.stop circle{fill:#d97706;stroke:#fdf3e0;stroke-width:2}.stop text{fill:#fdf3e0;font:600 13px system-ui}
.stop .num{fill:#291503;font:800 13px system-ui}.stop.sel circle{fill:#fbbf24}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,244,214,.06);border:1px solid rgba(253,230,138,.16);border-radius:20px;padding:16px}
.kpi b{font-size:27px;display:block}.kpi span{color:#e7c07a;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.step{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:11px 14px;border-radius:16px;background:rgba(255,244,214,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.step.sel{border-color:#f59e0b}.stone{flex:0 0 auto;width:34px;height:34px;border-radius:50% 46% 52% 48%;background:linear-gradient(135deg,#fbbf24,#b45309);color:#291503;font-weight:800;display:flex;align-items:center;justify-content:center}
.step small{color:#e7c07a}.story{font-size:17px;line-height:1.65;color:#fef3c7}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(253,230,138,.28);background:#140c03;color:#fdf3e0;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#f59e0b,#d97706);color:#291503;cursor:pointer;margin-top:12px}
.note{color:#d6a860;font-size:14px;line-height:1.55;margin-top:16px}.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:12px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1386</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card cobble"><h2 data-i18n="route"></h2>
<div class="row"><span data-i18n="order"></span><span class="pill">
<button data-order="chrono" data-i18n="chrono"></button><button data-order="shortest" data-i18n="shortest"></button></span></div>
<svg id="map" viewBox="0 0 640 460" style="width:100%;height:auto" role="img"></svg>
<p class="note" data-i18n="routehint"></p>
<h2 id="storyname"></h2><p class="story" id="story"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="stops"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="walk"></span><b id="k-walk">–</b></div>
<div class="kpi"><span data-i18n="visit"></span><b id="k-visit">–</b></div>
<div class="kpi"><span data-i18n="total"></span><b id="k-total">–</b></div>
<div class="kpi"><span data-i18n="span"></span><b id="k-span">–</b></div>
<div class="kpi"><span data-i18n="fit"></span><b id="k-fit" style="font-size:20px">–</b></div></div>
<h2 data-i18n="itinerary"></h2><div id="steps"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Historic City Guide",subtitle:"Walk a historic town stone by stone: stories and a walking route ordered by era or by shortest path, private and offline.",route:"Walking route on the cobblestones",routehint:"Click a numbered stone or a step to read its story.",order:"Route order",chrono:"Chronological",shortest:"Shortest walk",indicators:"Route indicators",stops:"Stops",walk:"Walk",visit:"Visiting",total:"Total",span:"Years of history",fit:"Fits in",half_day:"Half a day",full_day:"A full day",two_days:"Two days",itinerary:"Step-by-step itinerary",century:"century",minutes:"min",meters:"m",try:"Plan your own town",tryhint:"Paste JSON like the example ({\\"city\\":\\"...\\",\\"stops\\":[...]}) with x_m/y_m on a local metre grid and analyze locally.",analyze:"Build route",limits:"Honest limits: stories and coordinates are the ones you provide (the demo town is fictional). Check opening hours, accessibility and safety on site; this does not replace official heritage bodies or local guides.",square:"square",church:"church",museum:"museum",fort:"fort",street:"street",market:"market",bridge:"bridge",theatre:"theatre",house:"house",ok:"Route updated.",err:"Invalid JSON or stops."},
pt:{title:"Guia de Cidades Históricas",subtitle:"Caminhe por uma cidade histórica pedra por pedra: histórias e um roteiro a pé ordenado por época ou pelo caminho mais curto, privado e offline.",route:"Roteiro a pé sobre o calçamento",routehint:"Clique numa pedra numerada ou num passo para ler a história.",order:"Ordem do roteiro",chrono:"Cronológica",shortest:"Caminhada mais curta",indicators:"Indicadores do roteiro",stops:"Paradas",walk:"Caminhada",visit:"Visitas",total:"Total",span:"Anos de história",fit:"Cabe em",half_day:"Meio dia",full_day:"Um dia inteiro",two_days:"Dois dias",itinerary:"Itinerário passo a passo",century:"século",minutes:"min",meters:"m",try:"Planeje sua própria cidade",tryhint:"Cole JSON como o exemplo ({\\"city\\":\\"...\\",\\"stops\\":[...]}) com x_m/y_m numa grade local em metros e analise localmente.",analyze:"Montar roteiro",limits:"Limites honestos: histórias e coordenadas são as que você fornece (a vila da demo é fictícia). Confira horários, acessibilidade e segurança no local; isto não substitui órgãos oficiais de patrimônio nem guias locais.",square:"largo",church:"igreja",museum:"museu",fort:"forte",street:"rua",market:"mercado",bridge:"ponte",theatre:"teatro",house:"casa",ok:"Roteiro atualizado.",err:"JSON ou paradas inválidos."},
es:{title:"Guía de Ciudades Históricas",subtitle:"Recorre un pueblo histórico piedra a piedra: historias y una ruta a pie ordenada por época o por el camino más corto, privada y sin conexión.",route:"Ruta a pie sobre el empedrado",routehint:"Haz clic en una piedra numerada o en un paso para leer su historia.",order:"Orden de la ruta",chrono:"Cronológica",shortest:"Caminata más corta",indicators:"Indicadores de la ruta",stops:"Paradas",walk:"Caminata",visit:"Visitas",total:"Total",span:"Años de historia",fit:"Cabe en",half_day:"Medio día",full_day:"Un día entero",two_days:"Dos días",itinerary:"Itinerario paso a paso",century:"siglo",minutes:"min",meters:"m",try:"Planifica tu propio pueblo",tryhint:"Pega JSON como el ejemplo ({\\"city\\":\\"...\\",\\"stops\\":[...]}) con x_m/y_m en una cuadrícula local en metros y analiza localmente.",analyze:"Crear ruta",limits:"Límites honestos: las historias y coordenadas son las que aportas (el pueblo de la demo es ficticio). Comprueba horarios, accesibilidad y seguridad en el lugar; esto no sustituye a los organismos oficiales de patrimonio ni a los guías locales.",square:"plaza",church:"iglesia",museum:"museo",fort:"fuerte",street:"calle",market:"mercado",bridge:"puente",theatre:"teatro",house:"casa",ok:"Ruta actualizada.",err:"JSON o paradas no válidos."}};
let lang=localStorage.getItem("ara1386-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0,payload=null;
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function storyOf(p){return p["story_"+lang]||p.story||p.story_en||p.story_pt||p.story_es||"";}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.querySelectorAll("[data-order]").forEach(b=>b.classList.toggle("on",b.dataset.order===d.order));
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-walk").textContent=Math.round(d.total_walk_m)+" "+t.meters;
 document.getElementById("k-visit").textContent=Math.round(d.total_visit_min)+" "+t.minutes;
 document.getElementById("k-total").textContent=Math.round(d.total_min)+" "+t.minutes;
 document.getElementById("k-span").textContent=d.span_years;
 document.getElementById("k-fit").textContent=t[d.fit];
 const xs=d.route.map(p=>+p.x_m),ys=d.route.map(p=>+p.y_m);
 const minx=Math.min(...xs),maxx=Math.max(...xs),miny=Math.min(...ys),maxy=Math.max(...ys);
 const sx=v=>60+(maxx>minx?(v-minx)/(maxx-minx):.5)*500, sy=v=>400-(maxy>miny?(v-miny)/(maxy-miny):.5)*330;
 const pts=d.route.map(p=>sx(+p.x_m).toFixed(1)+","+sy(+p.y_m).toFixed(1)).join(" ");
 document.getElementById("map").innerHTML=
  '<polyline points="'+pts+'" fill="none" stroke="#b45309" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'+
  '<polyline points="'+pts+'" fill="none" stroke="#fbbf24" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>'+
  d.route.map((p,i)=>'<g class="stop'+(i===sel?" sel":"")+'" data-i="'+i+'"><circle cx="'+sx(+p.x_m)+'" cy="'+sy(+p.y_m)+'" r="17"/><text class="num" x="'+sx(+p.x_m)+'" y="'+(sy(+p.y_m)+5)+'" text-anchor="middle">'+(i+1)+'</text><text x="'+(sx(+p.x_m)+22)+'" y="'+(sy(+p.y_m)+4)+'">'+esc(p.name)+'</text></g>').join("");
 document.getElementById("steps").innerHTML=d.route.map((p,i)=>
  '<div class="step'+(i===sel?" sel":"")+'" data-i="'+i+'"><span class="stone">'+(i+1)+'</span><span><strong>'+esc(p.name)+'</strong><br><small>'+t[p.type]+' · '+p.year+' · '+p.century+'º '+t.century+' · '+p.visit_min+' '+t.minutes+(i?' · +'+Math.round(p.leg_from_prev_m)+' '+t.meters:'')+'</small></span></div>').join("");
 const p=d.route[sel];
 document.getElementById("storyname").textContent=p.name+" · "+p.year;
 document.getElementById("story").textContent=storyOf(p);
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
async function post(body){const r=await fetch("/api/roteiro",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0; return r.json();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1386-lang",lang);apply();});
document.querySelectorAll("[data-order]").forEach(b=>b.onclick=async()=>{if(!payload)return;
 try{payload.order=b.dataset.order;data=await post(payload);sel=0;render();}catch(e){document.getElementById("msg").textContent=I18N[lang].err;}});
document.getElementById("run").onclick=async()=>{try{payload=JSON.parse(document.getElementById("input").value);
 data=await post(payload);sel=0;render();document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;
 payload={city:d.city,order:d.order,stops:d.route.map(p=>{const s={...p};
  delete s.position;delete s.century;delete s.leg_from_prev_m;delete s.cumulative_m;delete s.arrival_min;return s;})};
 document.getElementById("input").value=JSON.stringify(payload,null,2);apply();});
apply();
</script></body></html>
"""
