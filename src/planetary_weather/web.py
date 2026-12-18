"""Trilingual web page for ARA 1446 (EN default / PT / ES)."""

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1446 — Planetary Weather</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:#070b18;color:#eef2ff}
.wrap{max-width:1180px;margin:0 auto;padding:28px 18px 48px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(30px,5vw,52px);margin:4px 0}.tag{color:#a5b4d4;max-width:640px}
.kicker{color:#38bdf8;font-weight:700;letter-spacing:.14em}
.langs{display:flex;gap:8px}.langs button{border:1px solid #2b3a5e;background:#111a30;color:#dbe7ff;border-radius:999px;padding:9px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:#38bdf8;color:#06202f;border-color:#38bdf8}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:26px}
.card{background:linear-gradient(160deg,rgba(56,189,248,.14),rgba(17,26,48,.92));border:1px solid #26365c;border-radius:24px;padding:20px;backdrop-filter:blur(8px)}
.card.off{opacity:.38}.disc{width:84px;height:84px;border-radius:50%;margin-bottom:12px;box-shadow:inset -18px -12px 0 rgba(0,0,0,.35)}
.big{font-size:46px;font-weight:800;line-height:1}.name{font-size:21px;font-weight:750;margin:6px 0}
.pills{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px}
.pill{border:1px solid #33507e;border-radius:999px;padding:5px 11px;font-size:13px;color:#c7dcff;background:rgba(56,189,248,.08)}
label.pick{display:flex;gap:8px;align-items:center;margin-top:14px;color:#a5b4d4;cursor:pointer}
.panel{margin-top:22px;background:#0e1730;border:1px solid #26365c;border-radius:24px;padding:22px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
.stat b{display:block;font-size:32px;color:#38bdf8}.stat span{color:#93a7cc;font-size:14px}
button.go{background:#38bdf8;color:#06202f;border:0;border-radius:999px;padding:12px 24px;font-weight:800;cursor:pointer;margin-top:16px}
.note{color:#93a7cc;font-size:14px;margin-top:18px}
</style></head><body><div class="wrap">
<header><div><div class="kicker">ARA 1446 · 127.0.0.1:14460</div>
<h1 data-i18n="title"></h1><p class="tag" data-i18n="tagline"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="cards" id="cards"></section>
<section class="panel"><h2 data-i18n="compareTitle"></h2>
<div class="stats" id="stats"></div>
<button class="go" id="go" data-i18n="compareBtn"></button>
<p class="note" data-i18n="limits"></p></section>
</div><script>
const I18N={
"en":{"title":"Planetary Weather","tagline":"Weather cards for every planet: temperature, pressure, wind and sky, compared side by side.","compareTitle":"Comparison extremes","compareBtn":"Compare selected planets","limits":"Published planetary averages, not live forecasts. Real conditions vary by place, season and altitude.","mean":"mean","range":"range","pressure":"pressure","wind":"peak wind","gravity":"gravity","day":"day length","pick":"include in comparison","hottest":"Hottest","coldest":"Coldest","windiest":"Windiest","gap":"Mean temperature gap","span":"Widest temperature span","bar":"bar","hours":"h","none":"Pick at least one planet."},
"pt":{"title":"Clima Planetário","tagline":"Cartões de clima para cada planeta: temperatura, pressão, vento e céu, comparados lado a lado.","compareTitle":"Extremos da comparação","compareBtn":"Comparar planetas selecionados","limits":"Médias planetárias publicadas, não previsões ao vivo. As condições reais variam por lugar, estação e altitude.","mean":"média","range":"variação","pressure":"pressão","wind":"vento máximo","gravity":"gravidade","day":"duração do dia","pick":"incluir na comparação","hottest":"Mais quente","coldest":"Mais frio","windiest":"Mais ventoso","gap":"Diferença de temperatura média","span":"Maior amplitude térmica","bar":"bar","hours":"h","none":"Escolha pelo menos um planeta."},
"es":{"title":"Clima Planetario","tagline":"Tarjetas de clima para cada planeta: temperatura, presión, viento y cielo, comparados lado a lado.","compareTitle":"Extremos de la comparación","compareBtn":"Comparar planetas seleccionados","limits":"Promedios planetarios publicados, no pronósticos en vivo. Las condiciones reales varían según lugar, estación y altitud.","mean":"media","range":"rango","pressure":"presión","wind":"viento máximo","gravity":"gravedad","day":"duración del día","pick":"incluir en la comparación","hottest":"Más caliente","coldest":"Más frío","windiest":"Más ventoso","gap":"Diferencia de temperatura media","span":"Mayor amplitud térmica","bar":"bar","hours":"h","none":"Elige al menos un planeta."}};
let lang=localStorage.getItem("ara1446-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function t(k){return I18N[lang][k]||k}
function applyLang(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=t(e.dataset.i18n));
 document.querySelectorAll(".langs button").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 localStorage.setItem("ara1446-lang",lang); if(data)render();}
document.querySelectorAll(".langs button").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;applyLang();});
function render(){const c=document.getElementById("cards");c.innerHTML="";
 data.planets.forEach(p=>{const d=document.createElement("article");d.className="card";
  d.innerHTML=`<div class="disc" style="background:${p.color}"></div><div class="big">${p.mean_c}°C</div>
  <div class="name">${p.name}</div><div>${t("mean")} · ${t("range")} ${p.min_c}°…${p.max_c}°C</div>
  <div class="pills"><span class="pill">${t("pressure")} ${p.pressure_bar} ${t("bar")}</span>
  <span class="pill">${t("wind")} ${p.wind_kmh} km/h</span><span class="pill">${t("gravity")} ${p.gravity_ms2} m/s²</span>
  <span class="pill">${t("day")} ${p.day_hours} ${t("hours")}</span><span class="pill">${p.atmosphere}</span></div>
  <label class="pick"><input type="checkbox" value="${p.name}" checked> ${t("pick")}</label>`;
  d.querySelector("input").onchange=e=>d.classList.toggle("off",!e.target.checked);c.appendChild(d);});
 const s=data.summary;
 document.getElementById("stats").innerHTML=
  [[t("hottest"),s.hottest+" "+s.hottest_mean_c+"°C"],[t("coldest"),s.coldest+" "+s.coldest_mean_c+"°C"],
   [t("windiest"),s.windiest+" "+s.windiest_kmh+" km/h"],[t("gap"),s.mean_temp_gap_c+"°C"],
   [t("span"),s.widest_span+" "+s.widest_span_c+"°C"]]
  .map(([k,v])=>`<div class="stat"><span>${k}</span><b>${v}</b></div>`).join("");}
document.getElementById("go").onclick=async()=>{
 const names=[...document.querySelectorAll("#cards input:checked")].map(i=>i.value);
 if(!names.length){alert(t("none"));return;}
 const r=await fetch("/api/compare",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({planets:names})});
 data=await r.json();render();};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;applyLang();});
applyLang();
</script></body></html>
"""
