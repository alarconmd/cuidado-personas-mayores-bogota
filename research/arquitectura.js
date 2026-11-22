let archCategory = "todas";
const archDefaults = {capacidad:20,banios:2,duchas:1,dormitorios:4,camasPostradas:0,puertas:8,mlPasamanos:30,mlRampas:0,tramosEscalera:0,pisos:1,area:200,ascensor:false,digital:true};
let archParams = {...archDefaults,area:DATA.presets[0].state.metros};
let archQty = {}, archPrices = {}, archContingency = 0;
const archParamLabels = {capacidad:"Capacidad / residentes",banios:"Baños accesibles totales",duchas:"De esos baños, con ducha",dormitorios:"Dormitorios",camasPostradas:"Camas de postrados",puertas:"Puertas generales a adecuar",mlPasamanos:"Pasamanos totales (m lineales)",mlRampas:"Rampas nuevas (m lineales)",tramosEscalera:"Tramos de escalera",pisos:"Número de pisos",area:"Área preliminar intervenida (m²)"};
const archMoney = new Intl.NumberFormat("es-CO",{style:"currency",currency:"COP",maximumFractionDigits:0});
const archNumber = value => {const n=Number(value);return Number.isFinite(n)&&n>=0?n:0;};
function archCostVisible(item) {
  const c=item.condicion;
  if (["todos","opcional"].includes(c)) return true;
  if (c === "pernocta") return ["pernocta","mixto"].includes(state.modelo);
  if (c === "multipiso") return archParams.pisos > 1;
  if (c === "rampas") return archParams.mlRampas > 0;
  if (c === "alimentos") return Boolean(state.alimentos);
  if (c === "ascensor") return Boolean(archParams.ascensor);
  if (c === "digital") return Boolean(archParams.digital);
  return true;
}
function archBaseQuantity(item) {
  const bases={fijo:1,capacidad:archParams.capacidad,banios:archParams.banios,duchas:archParams.duchas,humedos:archParams.banios+archParams.duchas,dormitorios:archParams.dormitorios,camasPostradas:archParams.camasPostradas,puertas:archParams.puertas,mlPasamanos:archParams.mlPasamanos,mlRampas:archParams.mlRampas,tramosEscalera:archParams.tramosEscalera,pisos:archParams.pisos,area:archParams.area};
  const value=(bases[item.base] ?? 0)*archNumber(item.factor);
  return Math.round((value+Number.EPSILON)*100)/100;
}
function archCurrentQuantity(item) {return Object.prototype.hasOwnProperty.call(archQty,item.id)?archQty[item.id]:archBaseQuantity(item);}
function archVisibleCosts() {return DATA.costs.filter(archCostVisible);}
function updateArchTotals() {
  let subtotal=0;
  archVisibleCosts().forEach(item=>{
    const line=archCurrentQuantity(item)*archNumber(archPrices[item.id]); subtotal+=line;
    const cell=document.querySelector(`[data-subtotal="${item.id}"]`); if(cell) cell.textContent=archMoney.format(line);
  });
  const contingency=subtotal*archNumber(archContingency)/100;
  if($("#arch-subtotal")) $("#arch-subtotal").textContent=archMoney.format(subtotal);
  if($("#arch-contingency-value")) $("#arch-contingency-value").textContent=archMoney.format(contingency);
  if($("#arch-total")) $("#arch-total").textContent=archMoney.format(subtotal+contingency);
}
function archMatrixHTML() {
  const query=$("#arch-search")?.value||"";
  const categories=[...new Set(DATA.dimensions.map(x=>x.categoria))].sort();
  const rows=DATA.dimensions.filter(x=>(archCategory==="todas"||x.categoria===archCategory)&&normalized(Object.values(x).flat().join(" ")).includes(normalized(query)));
  return `<section class="section-block"><div class="section-heading"><div><p class="eyebrow">67 CONTROLES · COTA + NUMERAL + MEDICIÓN</p><h2>Matriz para diseño, obra y visita</h2></div><a class="button ghost" href="matriz_dimensiones.csv" download>Descargar matriz CSV</a></div>
  <div class="toolbar"><input class="input grow" id="arch-search" type="search" value="${esc(query)}" placeholder="Buscar puerta, inodoro, timbre, mediacaña…" aria-label="Buscar dimensión"><select class="select" id="arch-category" aria-label="Filtrar por ambiente"><option value="todas">Todas las categorías</option>${categories.map(c=>`<option value="${esc(c)}" ${c===archCategory?"selected":""}>${esc(c)}</option>`).join("")}</select><span class="result-count">${rows.length} / ${DATA.dimensions.length}</span></div>
  <div class="arch-table-wrap"><table class="arch-table"><thead><tr><th>Control / elemento</th><th>Naturaleza</th><th>Cota o exigencia</th><th>Referencia y aplicación</th><th>Cómo verificar</th></tr></thead><tbody>${rows.map(x=>`<tr id="card-${x.id}"><td><strong>${x.id} · ${esc(x.elemento)}</strong><br><span class="small-muted">${esc(x.categoria)}</span></td><td>${badge("condicionado",x.estatus)}</td><td><strong>${esc(x.valor)}</strong><p>${esc(x.requisito)}</p></td><td><p>${esc(x.referencia)}</p><p class="small-muted">${esc(x.aplica)}</p>${sourceButtons(x.fuentes)}</td><td>${esc(x.verificacion)}</td></tr>`).join("")}</tbody></table></div>
  ${rows.length?"":`<div class="empty-state">No hay controles que coincidan.</div>`}<div class="notice"><strong>Regla de medición:</strong> NPT significa nivel de piso terminado. Las luces son libres y terminadas. El valor más restrictivo y el peor punto gobiernan; una cota aislada no certifica cumplimiento.</div></section>`;
}
function archParamsHTML() {
  return `<div class="arch-param-grid">${Object.entries(archParamLabels).map(([key,label])=>`<label><span>${esc(label)}</span><input type="number" min="0" step="${["mlPasamanos","mlRampas","area"].includes(key)?"0.01":"1"}" value="${esc(archParams[key])}" data-arch-param="${key}"></label>`).join("")}<label class="arch-check"><input type="checkbox" data-arch-param="ascensor" ${archParams.ascensor?"checked":""}><span>Incluir ascensor/plataforma en el costeo</span></label><label class="arch-check"><input type="checkbox" data-arch-param="digital" ${archParams.digital?"checked":""}><span>Incluir C54–C65 de trazabilidad digital</span></label></div><div class="arch-actions"><button class="button primary" id="arch-apply" type="button">Aplicar parámetros y recalcular</button><button class="button ghost" id="arch-reset" type="button">Restablecer hipótesis</button></div>`;
}
function archBudgetHTML() {
  const costs=archVisibleCosts();
  return `<section class="section-block" id="costeo"><div class="section-heading"><div><p class="eyebrow">${DATA.costs.length} PARTIDAS · PRECIOS NO INVENTADOS</p><h2>Costeo previo de adecuación y trazabilidad</h2></div><button class="button ghost" id="arch-export" type="button">Exportar presupuesto CSV</button></div>
  <div class="notice"><strong>Hipótesis editable, no cotización:</strong> escenario ${esc(modelNames[state.modelo])}. Los valores iniciales son ejemplos de cantidad. Al aplicar parámetros se restablecen cantidades manuales. Ingrese precios COP con cotizaciones reales; los elementos condicionales ocultos no hacen parte del total.</div>
  ${archParamsHTML()}<div class="arch-table-wrap"><table class="arch-table cost-table"><thead><tr><th>ID / partida</th><th>Unidad y alcance</th><th>Cantidad</th><th>Precio unitario COP</th><th>Subtotal</th></tr></thead><tbody>${costs.map(x=>`<tr><td><strong>${x.id} · ${esc(x.partida)}</strong><br><span class="small-muted">${esc(x.capitulo)} · ${esc(x.condicion)}</span></td><td><strong>${esc(x.unidad)}</strong><p>${esc(x.nota)}</p></td><td><input class="arch-number-input" type="number" min="0" step="0.01" value="${archCurrentQuantity(x)}" data-arch-qty="${x.id}" aria-label="Cantidad ${x.id}"></td><td><input class="arch-price-input" type="number" min="0" step="1000" value="${archPrices[x.id]||""}" placeholder="0" data-arch-price="${x.id}" aria-label="Precio unitario ${x.id}"></td><td><strong data-subtotal="${x.id}">$ 0</strong></td></tr>`).join("")}</tbody></table></div>
  <div class="arch-totals"><div><span>Subtotal de partidas visibles</span><strong id="arch-subtotal">$ 0</strong></div><label><span>Imprevistos editables (%; no es tarifa legal)</span><input id="arch-contingency" type="number" min="0" max="100" step="0.5" value="${archContingency}"></label><div><span>Valor de imprevistos</span><strong id="arch-contingency-value">$ 0</strong></div><div class="arch-grand-total"><span>Total preliminar cargado</span><strong id="arch-total">$ 0</strong></div></div>
  <p class="small-muted">Si todos los precios están en cero, el total es cero únicamente porque no hay cotizaciones, no porque la obra sea gratuita. Revise duplicidad C28/C29, cantidad de lavamanos C33 y camillas C45 según el diseño.</p></section>`;
}
function renderArchitecture() {
  $("#architecture-content").innerHTML=`${pageHead("08 · ARQUITECTURA PARA CUIDADO","Dimensiones exactas, verificación y costeo",`${DATA.dimensions.length} controles con norma/numeral y ${DATA.costs.length} partidas. Distingue obligación, especificación técnica y recomendación. No certifica un predio ni reemplaza los originales ICONTEC vigentes.`,`<a class="button ghost" href="presupuesto_adecuacion.csv" download>Partidas base CSV</a>`)}
  <div class="arch-metric-grid"><div><strong>1,20 / 1,50 m</strong><span>Pasillo público / cruce frecuente de dos sillas</span></div><div><strong>0,90 m</strong><span>Luz libre de puerta sanitaria</span></div><div><strong>Ø 1,50 m</strong><span>Giro libre en sanitario accesible</span></div><div><strong>0,85 × 1,20 m</strong><span>Ducha accesible mínima</span></div><div><strong>0,85–1,10 m</strong><span>Alarma de sanitario NPT</span></div></div>
  <div class="notice"><strong>Antes de arrendar o comprar:</strong> no se localizó en la Ley 1315 un m²/cama universal. El área surge del layout, aforo, dependencia, equipos y POT. Las reservas de 4,84 m² y 6,24 m² para baños son hipótesis de anteproyecto, no mínimos legales. ${sourceButtons(["N03","N14","N46"])}</div>
  ${archMatrixHTML()}${archBudgetHTML()}<section class="system-banner"><p class="eyebrow">DOSSIER DE VISITA</p><h2>Medir, probar, corregir y volver a medir.</h2><p>Planos as-built, cotas NPT, memorias de anclaje, pruebas de llamado y corte eléctrico, certificados, conceptos y simulacro asistido. Una falla crítica no se compensa con porcentaje de cumplimiento.</p><a class="button light" href="#informe">Leer secciones 7.5–7.8 del informe</a></section>`;
  updateArchTotals();
}
function exportArchBudget() {
  const cell=value=>`"${String(value??"").replace(/"/g,'""')}"`;
  const rows=[["capitulo","id","partida","unidad","cantidad","precio_unitario_cop","subtotal_cop","nota"]];
  Object.entries(archParamLabels).forEach(([key,label])=>rows.push(["Parámetros","",label,"",archParams[key],"","","Hipótesis editable"]));
  rows.push(["Parámetros","","Modelo","",modelNames[state.modelo],"","",""],["Parámetros","","Trazabilidad digital C54–C65","",archParams.digital?"Incluida":"Excluida","","","La selección no acredita permisos ni operación"]);
  archVisibleCosts().forEach(x=>{const qty=archCurrentQuantity(x),price=archNumber(archPrices[x.id]);rows.push([x.capitulo,x.id,x.partida,x.unidad,qty,price,qty*price,x.nota]);});
  const subtotal=archVisibleCosts().reduce((sum,x)=>sum+archCurrentQuantity(x)*archNumber(archPrices[x.id]),0);
  rows.push(["Resumen","","Subtotal","COP","","",subtotal,""],["Resumen","","Imprevistos","%","","",archContingency,""],["Resumen","","Total","COP","","",subtotal*(1+archNumber(archContingency)/100),"No es cotización ni certificado de cumplimiento"]);
  downloadText("presupuesto_adecuacion_arquitectura.csv","\uFEFF"+rows.map(row=>row.map(cell).join(",")).join("\r\n"),"text/csv;charset=utf-8");
  toast("Presupuesto exportado con parámetros, cantidades y precios cargados.");
}



