(() => {
"use strict";
const DATA = JSON.parse(document.getElementById("app-data").textContent);
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
const esc = (value) => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
const sourceMap = new Map(DATA.sources.map(item => [item.id, item]));
const permitMap = new Map(DATA.permits.map(item => [item.id, item]));
const defaultState = {copropiedad:false, ...DATA.presets[0].state};
let state = {...defaultState};
let activePreset = "esencial";
let activityLevel = "todos", permitLevel = "todos", sourceType = "todos";
let selectedJourney = "J01", selectedActivity = null, selectedPermit = null, selectedSource = null;
const modelNames = {dia:"Centro día social",pernocta:"Residencia con pernocta",mixto:"Modelo mixto día + pernocta",domicilio:"Acompañamiento a domicilio"};
const remoteNames = {ninguno:"Sin componente remoto",formacion:"Formación remota no clínica",teleorientacion:"Teleorientación en salud",telemonitoreo:"Teleconsulta o telemonitoreo clínico"};
const sourceButtons = ids => `<div class="source-tags">${ids.map(id => sourceMap.has(id) ? `<button type="button" data-source="${id}" aria-label="Abrir fuente ${id}">${id}</button>` : "").join("")}</div>`;
const badge = (type, text) => `<span class="badge ${esc(type)}">${esc(text || type)}</span>`;
const pageHead = (eyebrow, title, description, action = "") => `<div class="page-head"><div><p class="eyebrow">${esc(eyebrow)}</p><h1>${esc(title)}</h1><p>${esc(description)}</p></div>${action}</div>`;
const toast = message => {const el = $("#toast"); el.textContent = message; el.classList.add("show"); clearTimeout(toast.timer); toast.timer = setTimeout(() => el.classList.remove("show"), 2400);};
const external = (url, label = "Abrir fuente oficial") => `<a class="button ghost" href="${esc(url)}" target="_blank" rel="noopener">${esc(label)} ↗</a>`;

function renderHome() {
  $("#home-stats").innerHTML = [[DATA.sources.filter(x => x.id.startsWith("N")).length,"normas analizadas"],[DATA.activities.length,"actividades clasificadas"],[DATA.permits.length,"trámites y controles"],[DATA.dimensions.length,"controles dimensionales"],[DATA.journey.length+DATA.digitalJourney.length,"fases y momentos del cliente"]].map(([n,label]) => `<div class="stat"><strong>${n}</strong><span>${label}</span></div>`).join("");
  $("#updates-list").innerHTML = DATA.meta.actualizaciones.map(item => `<article class="update-item"><span class="update-date">${esc(item.fecha)}</span><div><h3>${esc(item.titulo)}</h3><p>${esc(item.detalle)}</p></div><button class="source-link" data-source="${item.fuente}">${item.fuente}</button></article>`).join("");
}

function showSource(id) {
  const item = sourceMap.get(id);
  if (!item) return;
  $("#source-detail").innerHTML = `<div class="source-detail-inner"><button class="source-close" data-close-source>Cerrar</button><p class="eyebrow">FUENTE ${esc(item.id)} · ${esc(item.tipo)}</p><h2 id="fuente-${esc(item.id)}">${esc(item.titulo)}</h2><dl><dt>Emisor</dt><dd>${esc(item.emisor)}</dd><dt>Año</dt><dd>${esc(item.anio)}</dd><dt>Lectura</dt><dd>${esc(item.vigencia)}</dd></dl><p>${esc(item.alcance)}</p><div class="chips">${(item.tags || []).map(tag => `<span class="chip">${esc(tag)}</span>`).join("")}</div>${external(item.url, "Consultar documento o trámite")}<p class="small-muted" style="margin-top:16px">Consulta realizada al ${esc(DATA.meta.corte)}. Verifique vigencia y versión antes de usarla en una decisión.</p></div>`;
  const dialog = $("#source-dialog");
  if (!dialog.open) dialog.showModal();
}

function downloadText(filename, content, type = "text/plain") {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([content], {type}));
  link.download = filename; link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

async function copyBriefing() {
  const text = $("#briefing-output").value;
  try {await navigator.clipboard.writeText(text);} catch (_) {$("#briefing-output").select(); document.execCommand("copy");}
  const button = $("#copy-briefing"); button.textContent = "¡Copiado!"; toast("Briefing copiado al portapapeles");
  setTimeout(() => button.textContent = "Copiar briefing", 1800);
}

function renderConfigurator() {
  const check = (key, label) => `<label class="check-field"><input type="checkbox" data-config="${key}" ${state[key] ? "checked" : ""}><span>${label}</span></label>`;
  $("#config-content").innerHTML = `${pageHead("02 · CONFIGURADOR DE ESCENARIO","Defina el perímetro antes del producto","Los cambios actualizan la arquitectura, los bloqueadores y el briefing al instante. No emiten viabilidad ni certificado de cumplimiento.")}
  <div class="preset-grid">${DATA.presets.map(p => `<button class="preset-button ${activePreset === p.id ? "active" : ""}" data-preset="${p.id}"><strong>${esc(p.nombre)}</strong><span>${esc(p.descripcion)}</span></button>`).join("")}</div>
  <div class="config-grid"><form class="panel control-panel" id="config-form"><h2>Su escenario</h2>
    <div class="control-group"><div class="field"><label for="cfg-modelo">Modalidad</label><select class="select" id="cfg-modelo" data-config="modelo">${Object.entries(modelNames).map(([v,n]) => `<option value="${v}" ${state.modelo === v ? "selected" : ""}>${n}</option>`).join("")}</select></div>
    <div class="field"><label for="cfg-area">Área de actividad preliminar</label><select class="select" id="cfg-area" data-config="area"><option value="proximidad">Proximidad</option><option value="estructurante">Estructurante</option><option value="grandes">Grandes servicios metropolitanos</option><option value="sin">Aún no se conoce</option></select></div>
    <div class="field"><label for="cfg-metros">Área construida estimada <span class="range-value" id="metros-label">${state.metros} m²</span></label><input class="range" id="cfg-metros" data-config="metros" type="range" min="80" max="16000" step="20" value="${state.metros}"></div>${check("obras","Hay obra o adecuación por revisar")}${check("bic","El predio puede tener afectación BIC")}${check("copropiedad","Existe copropiedad o propiedad horizontal")}</div>
    <div class="control-group"><h3>Servicio y talento</h3>${check("alimentos","Preparación o servicio de alimentos")}${check("enfermera","Enfermera directora / supervisora no clínica")}
    <div class="field"><label for="cfg-remoto">Componente a distancia</label><select class="select" id="cfg-remoto" data-config="remoto">${Object.entries(remoteNames).map(([v,n]) => `<option value="${v}" ${state.remoto === v ? "selected" : ""}>${n}</option>`).join("")}</select></div>
    <div class="field"><label for="cfg-meds">Medicamentos</label><select class="select" id="cfg-meds" data-config="medicamentos"><option value="ninguno">Sin apoyo del operador</option><option value="autoadministracion">Apoyo a autoadministración validado</option><option value="administracion">Preparación o administración</option></select></div>${check("terapia","Rehabilitación, psicoterapia o nutrición clínica")}${check("musica","Música ambiental o eventos")}${check("piscina","Piscina, spa o hidroterapia")}</div>
    <div class="control-group"><div class="field"><label for="cfg-transporte">Transporte</label><select class="select" id="cfg-transporte" data-config="transporte"><option value="ninguno">No se ofrece</option><option value="tercero">Tercero ordinario verificado</option><option value="propio">Vehículo propio</option><option value="asistencial">Transporte asistencial</option></select></div>
    <div class="field"><label for="cfg-salud">Quién responde por la salud</label><select class="select" id="cfg-salud" data-config="salud"><option value="externa">IPS / prestador externo habilitado</option><option value="propia">El propio operador asumiría salud</option></select></div></div>
  </form><div><div id="scenario-preview"></div><div class="panel" style="margin-top:16px"><div class="prompt-head"><h3>Briefing para validación profesional</h3><button class="button ghost" id="copy-briefing" type="button">Copiar briefing</button></div><p class="small-muted">Solo describe diferencias frente al escenario esencial. Revise y complete los datos del predio antes de compartir.</p><textarea class="prompt-output" id="briefing-output" readonly aria-label="Briefing generado"></textarea></div></div></div>`;
  syncConfigControls(); updateScenario();
}

function syncConfigControls() {
  $$('[data-config]', $("#config-form")).forEach(control => {
    const key = control.dataset.config;
    if (control.type === "checkbox") control.checked = Boolean(state[key]);
    else control.value = state[key];
  });
  $("#metros-label").textContent = `${state.metros} m²`;
  $$('[data-preset]').forEach(button => button.classList.toggle("active", button.dataset.preset === activePreset));
}

function scenarioRequirements() {
  const ids = new Set(["P01","P02","P03","P04","P06","P10","P12","P13"]);
  const warnings = [];
  const health = state.medicamentos === "administracion" || state.terapia || state.remoto === "telemonitoreo" || state.transporte === "asistencial";
  if (state.obras) ids.add("P05");
  if (state.modelo !== "domicilio") {ids.add("P08"); ids.add("P09");} else warnings.push("Domicilio: confirme con SDS la autorización aplicable y no convierta la oficina en alojamiento de facto.");
  if (state.alimentos) ids.add("P07");
  if (state.modelo === "pernocta" || state.modelo === "mixto") warnings.push("Pernocta: acredite mínimo dos personas nocturnas y aumente planta según camas, dependencia y evacuación; dos no es una ratio universal.");
  if (state.medicamentos !== "ninguno") ids.add("P11");
  if (state.medicamentos === "autoadministracion") warnings.push("Autoadministración: valide con SDS y prescriptor el envase cerrado, la capacidad del usuario y la prohibición de seleccionar, preparar o administrar.");
  if (state.medicamentos === "administracion") warnings.push("Administración/preparación: no la venda como servicio social propio; exige responsable sanitario, REPS/ReTHUS, prescripción y registros.");
  if (state.remoto === "teleorientacion") {ids.add("P11"); warnings.push("Teleorientación: documente actor y alcance. No fórmulas, órdenes, incapacidades, certificados ni solicitudes diagnósticas.");}
  if (state.remoto === "telemonitoreo") {ids.add("P11"); warnings.push("Telemedicina: el punto de enlace puede no requerir habilitación, pero el nodo y el prestador sí; acuerde historia clínica, datos y contingencia.");}
  if (state.terapia) {ids.add("P11"); warnings.push("Terapias: delimite actividad recreativa frente a intervención clínica y verifique servicio/modalidad del prestador.");}
  if (state.transporte !== "ninguno") ids.add("P15");
  if (state.transporte === "asistencial") {ids.add("P11"); warnings.push("Transporte asistencial: verifique REPS y documentación del vehículo; no basta rotular una ambulancia.");}
  if (state.musica) ids.add("P14");
  if (state.bic) {ids.add("P16"); warnings.push("BIC: el uso permitido no elimina conceptos patrimoniales previos.");}
  if (state.copropiedad) ids.add("P18");
  if (state.piscina) {ids.add("P19"); warnings.push("Piscina/spa: revise sanidad, bioseguridad y frontera entre recreación y terapia antes de incluirla.");}
  if (state.obras) warnings.push("Obra: arquitecto debe definir licencia/modalidad; no asuma exención por ser adecuación interior.");
  if (state.area === "sin") warnings.push("Área desconocida: no interprete el POT ni firme el predio hasta identificar área, tratamiento, uso y afectaciones.");
  else warnings.push(`POT: solicite concepto escrito para ${modelNames[state.modelo].toLowerCase()} y ${state.metros} m²; el área de actividad seleccionada no prueba compatibilidad.`);
  if (health && state.salud === "externa") warnings.push("Bloqueo comercial: los módulos clínicos deben figurar a nombre del prestador externo, con contrato y verificación REPS; no como servicio propio.");
  if (health && state.salud === "propia") warnings.push("Cambio de modelo: complete inscripción y constancia de servicios habilitados antes de ofertar; no opere la fase clínica bajo la autorización social.");
  return {ids:[...ids], warnings, health};
}

function briefingText() {
  const d = [];
  if (state.modelo !== defaultState.modelo) d.push(`cambié la modalidad a ${modelNames[state.modelo].toLowerCase()}`);
  if (state.area !== defaultState.area) d.push(`seleccioné otra área de actividad preliminar (${state.area})`);
  if (state.metros !== defaultState.metros) d.push(`estimo ${state.metros} m² construidos`);
  if (state.obras !== defaultState.obras) d.push(state.obras ? "ahora contemplo obra o adecuación" : "no contemplo obra inicial");
  if (state.alimentos !== defaultState.alimentos) d.push(state.alimentos ? "incorporé alimentación" : "retiré la alimentación del operador");
  if (state.enfermera !== defaultState.enfermera) d.push(state.enfermera ? "incorporé enfermera supervisora" : "retiré la enfermera supervisora del escenario");
  if (state.remoto !== defaultState.remoto) d.push(`el componente remoto será ${remoteNames[state.remoto].toLowerCase()}`);
  if (state.medicamentos !== defaultState.medicamentos) d.push(state.medicamentos === "autoadministracion" ? "quiero evaluar apoyo limitado a autoadministración" : state.medicamentos === "administracion" ? "quiero evaluar preparación o administración de medicamentos" : "el operador no apoyará medicamentos");
  if (state.terapia !== defaultState.terapia) d.push("incluí terapias clínicas");
  if (state.musica !== defaultState.musica) d.push(state.musica ? "incluí música o eventos" : "retiré la música ambiental");
  if (state.transporte !== defaultState.transporte) d.push(`el transporte será ${state.transporte}`);
  if (state.salud !== defaultState.salud) d.push("el operador asumiría salud propia en lugar de usar solo red externa");
  if (state.piscina !== defaultState.piscina) d.push("agregué piscina, spa o hidroterapia");
  if (state.bic !== defaultState.bic) d.push("marqué posible afectación patrimonial");
  if (state.copropiedad !== defaultState.copropiedad) d.push("el inmueble está en propiedad horizontal");
  const custom = d.length ? `Con relación al escenario esencial, ${d.join("; ")}.` : "Aún no he modificado el escenario esencial del configurador.";
  return `Solicito revisión jurídica, urbanística y operativa del escenario configurado en “Cuidado mayor, reglas claras” para Bogotá. El punto de partida es un centro social autorizado bajo la Ley 1315, con salud asignada a prestadores habilitados. ${custom}\n\nPor favor identifique bloqueadores de apertura, autorizaciones y conceptos prediales, frontera entre cuidado social y salud, responsables, contratos, datos personales y evidencias que deben existir antes de admitir usuarios. Revise especialmente los cambios 2026 de la Resolución Conjunta 1989, la Resolución 2080 y la Resolución 1644. No asuma que esta configuración equivale a cumplimiento ni que un radicado equivale a autorización.`;
}

function updateScenario() {
  const result = scenarioRequirements();
  const title = result.health ? (state.salud === "externa" ? "Requiere red sanitaria habilitada" : "Cambio de modelo: habilitación") : state.modelo === "domicilio" ? "Alcance social por confirmar con SDS" : "Ruta social a validar";
  const permits = result.ids.map(id => permitMap.get(id)).filter(Boolean);
  $("#scenario-preview").innerHTML = `<div class="panel"><div class="scenario-status"><div class="status-icon">+</div><div><h2>${title}</h2><p>${modelNames[state.modelo]} · ${state.metros} m² · ${state.salud === "externa" ? "salud externa" : "salud propia por habilitar"}</p></div></div>
  <div class="architecture"><div class="arch-column"><strong>Centro social</strong><p>${state.enfermera ? "Enfermera directora de calidad no clínica" : "Dirección técnica por definir"}<br>${state.alimentos ? "Alimentación incluida" : "Sin alimentación propia"}<br>${state.medicamentos === "ninguno" ? "Sin apoyo de medicamentos" : state.medicamentos === "autoadministracion" ? "Autoadministración condicionada" : "Administración fuera del núcleo"}</p></div><div class="arch-arrow">→</div><div class="arch-column"><strong>Coordinación</strong><p>${remoteNames[state.remoto]}<br>Consentimiento, registros, alertas y cierre de derivaciones.</p></div><div class="arch-arrow">→</div><div class="arch-column"><strong>${state.salud === "externa" ? "Red externa" : "Operador sanitario"}</strong><p>${result.health ? "Debe asumir los módulos clínicos configurados y acreditar servicio/modalidad." : "Disponible para necesidades clínicas; sin prestación clínica propia en el paquete base."}</p></div></div>
  <h3>Bloqueadores y condiciones que debe resolver</h3><ul class="warning-list">${result.warnings.map(w => `<li>${esc(w)}</li>`).join("")}</ul></div>
  <div class="panel" style="margin-top:16px"><div class="prompt-head"><h3>Capas a revisar (${permits.length})</h3><a href="#permisos" class="small-muted">Abrir matriz completa →</a></div><div class="permit-mini-list">${permits.map(p => `<a class="permit-mini" href="#permisos/${p.id}"><strong>${p.id} · ${esc(p.nombre)}</strong><span>${esc(p.estado)}</span></a>`).join("")}</div><div class="notice"><strong>Importante:</strong> la lista se adapta al escenario, pero no reemplaza el análisis de autoridad. Un control base no significa simple registro ni una condición “condicionada” significa autorización automática.</div></div>`;
  $("#briefing-output").value = briefingText();
  if ($("#property-content").children.length) renderProperty();
}

const normalized = value => String(value ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

function renderActivities() {
  const host = $("#activities-content");
  const previousSearch = $("#activity-search")?.value || "";
  const previousCategory = $("#activity-category")?.value || "todas";
  const categories = [...new Set(DATA.activities.map(x => x.categoria))].sort();
  const filtered = DATA.activities.filter(x => (activityLevel === "todos" || x.nivel === activityLevel) && (previousCategory === "todas" || x.categoria === previousCategory) && normalized(Object.values(x).flat().join(" ")).includes(normalized(previousSearch)));
  host.innerHTML = `${pageHead("03 · MATRIZ DE FRONTERA","Actividades: social, condicionada o salud","Clasificación de 30 tareas por su contenido real. Social no significa exento; condicionada exige cerrar supuestos; salud requiere responsable y servicio habilitado.",`<a class="button ghost" href="matriz_actividades.csv" download>Exportar CSV</a>`)}
  <div class="toolbar"><input class="input grow" id="activity-search" type="search" placeholder="Buscar medicamentos, baño, telemedicina…" value="${esc(previousSearch)}" aria-label="Buscar actividades"><select class="select" id="activity-category" aria-label="Filtrar categoría"><option value="todas">Todas las categorías</option>${categories.map(c => `<option ${c === previousCategory ? "selected" : ""}>${esc(c)}</option>`).join("")}</select><div class="segmented">${["todos","social","condicionado","salud"].map(v => `<button data-activity-level="${v}" class="${v === activityLevel ? "active" : ""}">${v}</button>`).join("")}</div><span class="result-count">${filtered.length} / ${DATA.activities.length}</span></div>
  <div class="card-grid">${filtered.map(x => `<article class="data-card ${selectedActivity === x.id ? "highlight" : ""}" id="card-${x.id}"><div class="data-card-head"><span class="small-muted">${x.id} · ${esc(x.categoria)}</span>${badge(x.nivel)}</div><h3>${esc(x.nombre)}</h3><p>${esc(x.resumen)}</p><details ${selectedActivity === x.id ? "open" : ""}><summary>Ver límite y diseño</summary><div class="detail-block"><strong>LÍMITE</strong><p>${esc(x.limite)}</p></div><div class="detail-block"><strong>DISEÑO RECOMENDADO</strong><p>${esc(x.diseno)}</p></div><div class="detail-block"><strong>CONTROLES RELACIONADOS</strong><div class="source-tags">${x.dispara.map(id => permitMap.has(id) ? `<a href="#permisos/${id}">${id}</a>` : "").join("")}</div></div>${sourceButtons(x.fuentes)}</details></article>`).join("") || `<div class="empty-state">No hay actividades que coincidan con los filtros.</div>`}</div>`;
}

function renderPermits() {
  const previousSearch = $("#permit-search")?.value || "";
  const filtered = DATA.permits.filter(x => (permitLevel === "todos" || x.estado === permitLevel) && normalized(Object.values(x).flat().join(" ")).includes(normalized(previousSearch)));
  $("#permits-content").innerHTML = `${pageHead("09 · RUTA DE CUMPLIMIENTO","Permisos, trámites y controles",`${DATA.permits.length} capas con autoridad, activación, paso a paso y evidencia. No todos son licencias; la distinción queda explícita.`,`<a class="button ghost" href="ruta_cumplimiento.csv" download>Exportar CSV</a>`)}
  <div class="toolbar"><input class="input grow" id="permit-search" type="search" placeholder="Buscar autoridad, permiso o evidencia…" value="${esc(previousSearch)}" aria-label="Buscar trámites"><div class="segmented">${["todos","base","condicionado","salud"].map(v => `<button data-permit-level="${v}" class="${v === permitLevel ? "active" : ""}">${v}</button>`).join("")}</div><span class="result-count">${filtered.length} / ${DATA.permits.length}</span></div>
  <div class="card-grid">${filtered.map(x => `<article class="data-card ${selectedPermit === x.id ? "highlight" : ""}" id="card-${x.id}"><div class="data-card-head"><span class="small-muted">${x.id}</span>${badge(x.estado)}</div><h3>${esc(x.nombre)}</h3><p><strong>Autoridad:</strong> ${esc(x.autoridad)}</p><p>${esc(x.cuando)}</p><details ${selectedPermit === x.id ? "open" : ""}><summary>Ver paso a paso y evidencia</summary><div class="detail-block"><strong>PASOS</strong><ol>${x.pasos.map(step => `<li>${esc(step)}</li>`).join("")}</ol></div><div class="detail-block"><strong>EVIDENCIA A CONSERVAR</strong><p>${esc(x.evidencia)}</p></div>${x.nota ? `<div class="notice"><strong>Nota:</strong> ${esc(x.nota)}</div>` : ""}<div style="margin-top:14px">${external(x.pagina,"Abrir canal o norma")}</div>${sourceButtons(x.fuentes)}</details></article>`).join("") || `<div class="empty-state">No hay controles que coincidan con los filtros.</div>`}</div>`;
}

function renderJourney() {
  const item = DATA.journey.find(x => x.id === selectedJourney) || DATA.journey[0];
  $("#journey-content").innerHTML = `${pageHead("04 · EXPERIENCIA Y CUMPLIMIENTO","El viaje de la persona mayor y su familia","Dieciséis fases conectan venta, contratos, cuidado, salud, datos, salida y mejora. Seleccione una etapa para ver evidencias y alertas.",`<a class="button primary" href="#trazabilidad">Abrir viaje digital B01–B14</a>`)}
  <select class="select mobile-select" id="journey-select" aria-label="Seleccionar fase">${DATA.journey.map(x => `<option value="${x.id}" ${x.id === item.id ? "selected" : ""}>${esc(x.fase)}</option>`).join("")}</select>
  <div class="split-view"><div class="item-list">${DATA.journey.map(x => `<button class="item-button ${x.id === item.id ? "active" : ""}" data-journey="${x.id}"><span>${x.id.slice(1)}</span><strong>${esc(x.fase.replace(/^\d+\.\s*/,""))}</strong></button>`).join("")}</div><article class="detail-panel"><p class="eyebrow">${esc(item.id)} · FASE DEL CLIENTE</p><h2>${esc(item.fase)}</h2><p class="lead">${esc(item.promesa)}</p><div class="detail-grid"><div class="detail-block"><strong>QUÉ DEBE OCURRIR</strong><p>${esc(item.acciones)}</p></div><div class="detail-block"><strong>OBLIGACIONES Y LÍMITES</strong><p>${esc(item.obligaciones)}</p></div><div class="detail-block"><strong>EVIDENCIAS QUE DEBEN EXISTIR</strong><p>${esc(item.artefactos)}</p></div><div class="detail-block"><strong>ALERTAS</strong><p>${esc(item.alertas)}</p></div></div><div class="detail-block"><strong>CONTROLES RELACIONADOS</strong><div class="source-tags">${item.permisos.map(id => permitMap.has(id) ? `<a href="#permisos/${id}">${id}</a>` : "").join("")}</div></div>${sourceButtons(item.fuentes)}<div class="detail-block"><strong>CONTINÚA EN EL VIAJE DIGITAL</strong><p>Cada enlace abre el momento, la evidencia y la puerta de no avance correspondiente.</p><div class="arch-actions">${traceJourneyLinks(item.id)}</div></div></article></div>`;
}

function renderRoute() {
  $("#route-content").innerHTML = `${pageHead("06 · IMPLEMENTACIÓN","Ruta de apertura con puertas de decisión",`${DATA.route.length} etapas, incluida la puerta digital H09. Cada puerta impide avanzar cuando faltan condiciones esenciales; un calendario no puede sustituir una autorización.`)}<div class="route-list">${DATA.route.map(x => `<article class="route-item"><div class="route-number">${esc(x.numero)}</div><div class="route-card"><p class="eyebrow">${esc(x.id)}</p><h2>${esc(x.nombre)}</h2><p><strong>Objetivo:</strong> ${esc(x.objetivo)}</p><p><strong>Entregables:</strong> ${esc(x.entregables)}</p><div class="route-gate"><strong>PUERTA:</strong> ${esc(x.puerta)}</div>${sourceButtons(x.fuentes)}</div></article>`).join("")}</div>`;
}

const structuralGroups = [
  {title:"Acceso y circulación",items:["Circulación vertical segura con cabida para silla de ruedas o camilla si hay más de un piso.","Pasillos iluminados para camilla, sin desniveles o con rampas y pasamanos.","Escaleras sin caracol ni peldaños en abanico, ancho para dos personas, pasamanos a ambos lados y peldaños evidenciados.","Rutas accesibles según Decreto 1538, normas técnicas y proyecto aprobado.","Patio, terraza o jardín para recreación."]},
  {title:"Espacios de convivencia y apoyo",items:["Oficina o recepción que permita entrevistas privadas.","Salas de estar/usos múltiples con capacidad conjunta, luz natural, comunicación y recreación.","Comedor o comedores para al menos el 50 % de residentes simultáneamente.","Cocina sanitaria con pisos/paredes lavables, ventilación y dotación según raciones.","Zonas diferenciadas, iluminadas y sin barreras."]},
  {title:"Dormitorios y baños",items:["Dormitorios con luz y ventilación natural, guardarropa por persona y nochero por cama.","Circulación según autonomía y timbre continuo por habitación o por cama en postrados.","Baños cercanos, accesibles, iluminados y señalizados; lavamanos en dormitorios de postrados.","Duchas con entrada de silla de ruedas, inodoro, lavamanos, agua fría/caliente y agarraderas.","Pisos antideslizantes, espacio para baño auxiliado y timbre continuo."]},
  {title:"Flujos y áreas técnicas",items:["Lugar cerrado para equipamiento e insumos mínimos y archivo; no equivale a licencia clínica.","Cuarto cerrado y ventilado para útiles de aseo y poceta.","Lavandería y separación de ropa sucia/limpia, también si se terceriza.","Almacenamiento hermético transitorio de residuos.","Separación de residuos sanitarios y cortopunzantes gestionados por el prestador correspondiente."]},
  {title:"Estructura, incendio y evacuación",items:["Revisión de licencias, estructura, cargas, tanques, ascensores y elementos no estructurales.","Detección, alarma audible/visual, iluminación de emergencia y señalización según proyecto.","Recorridos y salidas con estrategia para movilidad y cognición diversa.","Concepto Bomberos vigente, inspección según riesgo y mantenimiento de sistemas.","Simulacros diurnos/nocturnos con camilla, silla de ruedas y apoyos; acciones cerradas."]},
  {title:"Sanidad, redes y mantenimiento",items:["Tanques lavados y desinfectados al menos semestralmente y ante circunstancias especiales.","Programas de alimentos, alérgenos, temperaturas, limpieza, plagas y hojas de seguridad.","Certificados eléctrico y de gas por instaladores autorizados.","Mantenimiento de ascensores, timbres, calentadores, cocina, lavandería y dispositivos.","Continuidad de agua, energía, conectividad y acceso a registros con respaldo probado."]}
];

function renderProperty() {
  $("#property-content").innerHTML = `${pageHead("07 · PREDIO Y PLANTA FÍSICA","POT, uso del suelo y estructura","Una lectura conjunta del Decreto 555, la Ley 1315, accesibilidad, obra, incendio y sanidad. La clasificación final exige dirección, CHIP y concepto predial.")}
  <div class="notice"><strong>Escenario configurado:</strong> ${modelNames[state.modelo]}, ${state.metros} m², área preliminar ${esc(state.area)}. Esta selección no demuestra que el uso sea permitido ni reemplaza el concepto emitido por curaduría urbana.</div>
  <div class="property-grid"><article class="use-card"><p class="eyebrow">ARTÍCULO 233 · POT</p><h2>Uso residencial</h2><p>Incluye vivienda unifamiliar, bifamiliar, multifamiliar o colectiva y <strong>soluciones habitacionales con servicios para estudiantes, adulto mayor y medicalizadas</strong>.</p><ul><li>Analizar permanencia y modelo residencial real.</li><li>Revisar área de actividad, polígonos y condiciones específicas.</li><li>“Medicalizada” no equivale a habilitación sanitaria.</li></ul>${sourceButtons(["N09","N22"])}</article><article class="use-card"><p class="eyebrow">ARTÍCULOS 233 Y 243 · POT</p><h2>Uso dotacional</h2><p>Comprende cuidado y servicios sociales públicos o privados y alberga equipamientos del Sistema del Cuidado. La tabla lo localiza en todas las áreas, con reglas y mitigación.</p><ul><li>Tipo 1: sin mitigación urbanística según tabla; MA1 y MA8.</li><li>Tipos 2 y 3: combinaciones de MU1, MU2 y MU3.</li><li>El área, mezcla y tratamiento deben quedar en el concepto.</li></ul>${sourceButtons(["N09","R07"])}</article></div><div class="notice"><strong>Canal del concepto:</strong> desde 08-08-2023 se radica en curadurías urbanas. <a href="https://curaduria1.com.co/" target="_blank" rel="noopener">Curaduría 1</a> informó el 29-05-2026 atención presencial para conceptos de uso; confirme la modalidad en la curaduría elegida. ${sourceButtons(["R19"])}</div>
  <section class="section-block"><div class="section-heading"><div><p class="eyebrow">ANTES DE ARRENDAR O COMPRAR</p><h2>Expediente de ocho verificaciones</h2></div></div><div class="panel"><ol><li>Dirección normalizada, CHIP y matrícula inmobiliaria.</li><li>Área de terreno/construcción por uso, planos y camas.</li><li>Destinación actual, licencias, reconocimientos y catastro.</li><li>Área de actividad, tratamiento, norma común y copropiedad.</li><li>Modalidad, horarios, capacidad, alimentación, terceros y transporte descritos por escrito.</li><li>Afectaciones, riesgo, suelo de protección, BIC y sectores especiales.</li><li>Tabla del artículo 243, acciones MU/MA, movilidad y accesibilidad.</li><li>Concepto emitido por curaduría urbana y cláusula de salida por inviabilidad urbanística, técnica o sanitaria.</li></ol><div class="notice"><strong>El concepto informa:</strong> no autoriza actividad económica ni obra. REPS tampoco corrige un uso del suelo incompatible.</div></div></section>
  <section class="section-block"><div class="section-heading"><div><p class="eyebrow">LISTA TÉCNICA DERIVADA DE LEY 1315</p><h2>Seis frentes de diligencia estructural</h2></div>${sourceButtons(["N03","N14","N13","N18"])}</div>${structuralGroups.map((g,i) => `<details class="data-card" style="margin-bottom:10px" ${i === 0 ? "open" : ""}><summary>${esc(g.title)}</summary><ul>${g.items.map(x => `<li>${esc(x)}</li>`).join("")}</ul></details>`).join("")}<div class="notice"><strong>Dimensiones ya desagregadas:</strong> use la <a href="#dimensiones"><u>matriz de 67 controles y costeo de 65 partidas</u></a>. Las cotas no reemplazan la medición del proyecto real. Extintores no compensan una evacuación inviable, y dos personas nocturnas es solo el mínimo legal.</div></section>`;
}

/*__ARQUITECTURA__*/

/*__TRAZABILIDAD__*/

function renderModels() {
  const models = DATA.sources.filter(x => x.id.startsWith("M"));
  $("#models-content").innerHTML = `${pageHead("10 · BIBLIOTECA DE DISEÑO","Modelos modulares para adaptar, no copiar","Manuales SDIS, listas SDS y política de cuidado. Son referentes técnicos: no certifican a un privado ni reemplazan autorizaciones.")}<div class="notice"><strong>Regla de uso:</strong> tome rutas, protocolos e indicadores; contrastelos con la Ley 1315 y su contrato real. No anuncie “certificación SDIS” por utilizar estos documentos.</div><div class="model-grid">${models.map(x => `<article class="model-card"><div class="model-meta"><span>${x.id} · ${esc(x.tipo)}</span><span>${esc(x.anio)}</span></div><h2>${esc(x.titulo)}</h2><p>${esc(x.alcance)}</p><div class="chips">${(x.tags || []).map(t => `<span class="chip">${esc(t)}</span>`).join("")}</div><div style="margin-top:16px">${external(x.url,"Abrir documento")}</div></article>`).join("")}</div>`;
}

function renderQuality() {
  $("#quality-content").innerHTML = `${pageHead("11 · SISTEMA DE MEJORA","Calidad que puede demostrarse",`${DATA.quality.length} indicadores con fórmula y lectura. No contienen valores ficticios ni metas legales inventadas: el equipo define línea base y umbrales por riesgo.`)}<div class="preset-grid"><div class="use-card"><h3>Derechos</h3><p>Autonomía, apoyos, ajustes y quejas sin represalia.</p></div><div class="use-card"><h3>Seguridad</h3><p>Turnos, competencias, caídas, alimentos y evacuación.</p></div><div class="use-card"><h3>Coordinación</h3><p>Derivaciones, REPS/ReTHUS y continuidad.</p></div><div class="use-card"><h3>Experiencia</h3><p>Participación, metas, PQR y comunidad.</p></div></div><div class="kpi-grid">${DATA.quality.map(x => `<article class="kpi-card"><span class="kpi-id">${x.id} · ${esc(x.tipo)}</span><h3>${esc(x.nombre)}</h3><p class="kpi-formula">${esc(x.formula)}</p><p>${esc(x.lectura)}</p></article>`).join("")}</div><div class="notice"><strong>Evite el incentivo perverso:</strong> “cero reportes” puede significar miedo a informar. Mire daño, causas, recurrencia y acciones eficaces, no solo cantidad de incidentes.</div>`;
}

function renderSources() {
  const previousSearch = $("#source-search")?.value || "";
  const filtered = DATA.sources.filter(x => (sourceType === "todos" || x.id.startsWith(sourceType)) && normalized(Object.values(x).flat().join(" ")).includes(normalized(previousSearch)));
  $("#sources-content").innerHTML = `${pageHead("13 · TRAZABILIDAD DOCUMENTAL","Fuentes y trazabilidad documental","Normas, canales, referentes y copias de consulta con lectura de vigencia. Las copias no son publicación oficial de ICONTEC: coteje edición y original antes de proyectar o construir.",`<a class="button ghost" href="fuentes.csv" download>Exportar CSV</a>`)}<div class="toolbar"><input class="input grow" id="source-search" type="search" placeholder="Buscar Ley 1315, POT, REPS, centro día…" value="${esc(previousSearch)}" aria-label="Buscar fuentes"><div class="segmented">${[["todos","Todos"],["N","Normas"],["R","Trámites"],["M","Modelos"]].map(([v,n]) => `<button data-source-type="${v}" class="${v === sourceType ? "active" : ""}">${n}</button>`).join("")}</div><span class="result-count">${filtered.length} / ${DATA.sources.length}</span></div><div class="card-grid">${filtered.map(x => `<article class="data-card ${selectedSource === x.id ? "highlight" : ""}" id="card-${x.id}"><div class="data-card-head"><span class="small-muted">${x.id} · ${esc(x.tipo)}</span><span class="small-muted">${esc(x.anio)}</span></div><h3>${esc(x.titulo)}</h3><p><strong>${esc(x.emisor)}</strong></p><p>${esc(x.alcance)}</p><div class="detail-block"><strong>VIGENCIA / LECTURA</strong><p>${esc(x.vigencia)}</p></div><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:14px"><button class="button ghost" data-source="${x.id}">Ficha</button>${external(x.url,"Original ↗")}</div></article>`).join("") || `<div class="empty-state">No hay fuentes que coincidan.</div>`}</div>`;
}

const searchCorpus = [
  ...DATA.activities.map(x => ({title:`${x.id} · ${x.nombre}`,type:`Actividad · ${x.nivel}`,hash:`actividades/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.permits.map(x => ({title:`${x.id} · ${x.nombre}`,type:`Control · ${x.estado}`,hash:`permisos/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.journey.map(x => ({title:x.fase,type:"Viaje del cliente",hash:`viaje/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.sources.map(x => ({title:`${x.id} · ${x.titulo}`,type:`Fuente · ${x.tipo}`,hash:`fuentes/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.quality.map(x => ({title:`${x.id} · ${x.nombre}`,type:"Indicador",hash:"calidad",text:Object.values(x).flat().join(" ")})),
  ...DATA.route.map(x => ({title:`${x.id} · ${x.nombre}`,type:"Ruta de apertura",hash:"apertura",text:Object.values(x).flat().join(" ")})),
  ...DATA.dimensions.map(x => ({title:`${x.id} · ${x.elemento}`,type:`Dimensión · ${x.categoria}`,hash:`dimensiones/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.costs.map(x => ({title:`${x.id} · ${x.partida}`,type:`Costeo · ${x.capitulo}`,hash:"dimensiones",text:Object.values(x).flat().join(" ")})),
  ...DATA.differentiators.map(x=>({title:`${x.id} · ${x.titulo}`,type:"Diferenciación",hash:`trazabilidad/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.privacy.map(x=>({title:`${x.id} · ${x.nombre}`,type:"Perfil de privacidad",hash:`trazabilidad/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.modules.map(x=>({title:`${x.id} · ${x.nombre}`,type:`Módulo · ${x.nivel}`,hash:`trazabilidad/${x.id}`,text:Object.values(x).flat().join(" ")})),
  ...DATA.digitalJourney.map(x=>({title:`${x.id} · ${x.titulo}`,type:"Viaje digital",hash:`trazabilidad/${x.id}`,text:Object.values(x).flat().join(" ")}))
];

function openSearch() {
  const dialog = $("#search-dialog");
  if (!dialog.open) dialog.showModal();
  $("#global-search").value = ""; $("#search-results").innerHTML = `<div class="empty-state">Busque en ${DATA.activities.length} actividades, ${DATA.permits.length} controles, ${DATA.dimensions.length} dimensiones, ${DATA.costs.length} partidas y todas las fuentes.</div>`;
  setTimeout(() => $("#global-search").focus(), 50);
}

function renderGlobalSearch() {
  const query = $("#global-search").value.trim();
  if (query.length < 2) {$("#search-results").innerHTML = `<div class="empty-state">Escriba al menos dos letras.</div>`; return;}
  const results = searchCorpus.filter(x => normalized(`${x.title} ${x.text}`).includes(normalized(query))).slice(0, 35);
  $("#search-results").innerHTML = results.map(x => `<button class="search-result" data-go="${esc(x.hash)}"><span>${esc(x.type)}</span><strong>${esc(x.title)}</strong></button>`).join("") || `<div class="empty-state">Sin resultados para “${esc(query)}”.</div>`;
}

function setMenu(open) {
  const mobile = matchMedia("(max-width:980px)").matches;
  const sidebar = $(".sidebar");
  sidebar.classList.toggle("open", Boolean(open));
  sidebar.inert = mobile && !open;
  $("#menu-button").setAttribute("aria-expanded", String(Boolean(open)));
  $("#menu-button").setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
}

function navigate() {
  const raw = location.hash.replace(/^#/, "") || "inicio";
  if (raw.startsWith("fuente-")) {showSource(raw.replace("fuente-", "")); return;}
  const [requested, id] = raw.split("/");
  const valid = new Set(["inicio","configurador","actividades","viaje","trazabilidad","apertura","inmueble","dimensiones","permisos","modelos","calidad","informe","fuentes"]);
  const view = valid.has(requested) ? requested : "inicio";
  if (view === "actividades" && id && DATA.activities.some(x => x.id === id)) {selectedActivity = id; activityLevel = "todos"; if ($("#activity-search")) $("#activity-search").value = ""; if ($("#activity-category")) $("#activity-category").value = "todas"; renderActivities();}
  if (view === "permisos" && id && DATA.permits.some(x => x.id === id)) {selectedPermit = id; permitLevel = "todos"; if ($("#permit-search")) $("#permit-search").value = ""; renderPermits();}
  if (view === "viaje" && id && DATA.journey.some(x => x.id === id)) {selectedJourney = id; renderJourney();}
  if (view === "trazabilidad" && id) {if(DATA.digitalJourney.some(x=>x.id===id)) selectedDigitalJourney=id; if(DATA.privacy.some(x=>x.id===id)){selectedPrivacy=id;demoSwitches={...privacySettings[id]};} renderTrace(); if(id.startsWith("T")){const card=$(`#card-${CSS.escape(id)}`);if(card?.tagName==="DETAILS")card.open=true;}}
  if (view === "dimensiones" && id && DATA.dimensions.some(x => x.id === id)) {archCategory = "todas"; const input=$("#arch-search"); if(input) input.value=""; renderArchitecture();}
  if (view === "fuentes" && id && sourceMap.has(id)) {selectedSource = id; sourceType = "todos"; if ($("#source-search")) $("#source-search").value = ""; renderSources();}
  $$(".view").forEach(el => el.classList.toggle("active", el.id === `view-${view}`));
  $$("#main-nav a").forEach(a => a.classList.toggle("active", a.dataset.view === view));
  document.title = `${$(`#view-${view}`).dataset.title} · Cuidado mayor Bogotá`;
  setMenu(false);
  if (id && ["actividades","permisos","fuentes","dimensiones","trazabilidad"].includes(view)) setTimeout(() => $(`#card-${CSS.escape(id)}`)?.scrollIntoView({block:"center",behavior:"smooth"}), 100);
  else if (!location.hash.startsWith("#fuente-")) window.scrollTo({top:0,behavior:"auto"});
}

function rerenderKeepingFocus(target, render) {
  const position = target.selectionStart;
  render();
  const replacement = document.getElementById(target.id);
  if (replacement) {replacement.focus(); try {replacement.setSelectionRange(position, position);} catch (_) {}}
}

document.addEventListener("click", event => {
  const source = event.target.closest("[data-source]");
  if (source) {event.preventDefault(); showSource(source.dataset.source); return;}
  if (event.target.closest("[data-close-source]")) {$("#source-dialog").close(); return;}
  const preset = event.target.closest("[data-preset]");
  if (preset) {const item = DATA.presets.find(x => x.id === preset.dataset.preset); if (item) {state = {copropiedad:false, ...item.state}; activePreset = item.id; syncConfigControls(); updateScenario();} return;}
  const digital = event.target.closest("[data-digital-journey]");
  if (digital) {selectedDigitalJourney=digital.dataset.digitalJourney;history.replaceState(null,"",`#trazabilidad/${selectedDigitalJourney}`);renderTrace();setTimeout(()=>$(`#card-${selectedDigitalJourney}`)?.scrollIntoView({block:"center",behavior:"smooth"}),30);return;}
  const privacy = event.target.closest("[data-privacy]");
  if (privacy) {selectedPrivacy=privacy.dataset.privacy;demoSwitches={...privacySettings[selectedPrivacy]};history.replaceState(null,"",`#trazabilidad/${selectedPrivacy}`);renderTrace();setTimeout(()=>$("#trace-dashboard")?.scrollIntoView({block:"start",behavior:"smooth"}),30);return;}
  const role = event.target.closest("[data-demo-role]");
  if (role) {demoRole=role.dataset.demoRole;renderTrace();setTimeout(()=>$("#trace-dashboard")?.scrollIntoView({block:"start"}),20);return;}
  const traceScroll = event.target.closest("[data-trace-scroll]");
  if (traceScroll) {$(`#${traceScroll.dataset.traceScroll}`)?.scrollIntoView({block:"start",behavior:"smooth"});return;}
  if (event.target.closest("#copy-value")) {copyTraceValue();return;}
  if (event.target.closest("#export-digital-journey")) {traceCSV(DATA.digitalJourney,"viaje_trazabilidad_B01_B14.csv");return;}
  if (event.target.closest("#export-demo")) {traceCSV(traceVisibleEvents().map(x=>({...x,vista:demoRole,perfil:selectedPrivacy,simulacion:true})),"dashboard_sintetico.csv");return;}
  const activity = event.target.closest("[data-activity-level]");
  if (activity) {activityLevel = activity.dataset.activityLevel; renderActivities(); return;}
  const permit = event.target.closest("[data-permit-level]");
  if (permit) {permitLevel = permit.dataset.permitLevel; renderPermits(); return;}
  const sourceTypeButton = event.target.closest("[data-source-type]");
  if (sourceTypeButton) {sourceType = sourceTypeButton.dataset.sourceType; renderSources(); return;}
  if (event.target.closest("#arch-apply")) {$$("[data-arch-param]").forEach(input=>{archParams[input.dataset.archParam]=input.type==="checkbox"?input.checked:archNumber(input.value);});archQty={};renderArchitecture();toast("Cantidades recalculadas; revise cada partida antes de cotizar.");return;}
  if (event.target.closest("#arch-reset")) {archParams={...archDefaults,area:state.metros};archQty={};archPrices={};archContingency=0;renderArchitecture();toast("Hipótesis restablecida; precios borrados.");return;}
  if (event.target.closest("#arch-export")) {exportArchBudget();return;}
  const journey = event.target.closest("[data-journey]");
  if (journey) {location.hash = `viaje/${journey.dataset.journey}`; return;}
  const go = event.target.closest("[data-go]");
  if (go) {location.hash = go.dataset.go; $("#search-dialog").close(); return;}
  if (event.target.closest("#copy-briefing")) {copyBriefing(); return;}
  if (event.target.closest("#search-trigger")) {openSearch(); return;}
  if (event.target.closest("#search-close")) {$("#search-dialog").close(); return;}
  if (event.target.closest("#sidebar-close") || event.target.closest("#nav-backdrop")) {setMenu(false); return;}
  if (event.target.closest("#menu-button")) {setMenu(!$(".sidebar").classList.contains("open")); return;}
  if (event.target.closest("#theme-toggle")) {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    $("#theme-toggle").textContent = next === "dark" ? "Tema claro" : "Tema oscuro";
    $("meta[name='theme-color']").content = next === "dark" ? "#0b1513" : "#f2f0e9";
    try {localStorage.setItem("cuidado-theme", next);} catch (_) {}
  }
});

document.addEventListener("input", event => {
  const target = event.target;
  if (target.matches("[data-config]")) {
    const key = target.dataset.config;
    state[key] = target.type === "checkbox" ? target.checked : target.type === "range" ? Number(target.value) : target.value;
    activePreset = null; syncConfigControls(); updateScenario(); return;
  }
  if (target.matches("[data-arch-qty]")) {archQty[target.dataset.archQty]=archNumber(target.value);updateArchTotals();return;}
  if (target.matches("[data-arch-price]")) {archPrices[target.dataset.archPrice]=archNumber(target.value);updateArchTotals();return;}
  if (target.id === "arch-contingency") {archContingency=Math.min(100,archNumber(target.value));updateArchTotals();return;}
  if (target.id === "arch-search") {rerenderKeepingFocus(target,renderArchitecture);return;}
  if (target.id === "activity-search") {rerenderKeepingFocus(target, renderActivities); return;}
  if (target.id === "permit-search") {rerenderKeepingFocus(target, renderPermits); return;}
  if (target.id === "source-search") {rerenderKeepingFocus(target, renderSources); return;}
  if (target.id === "global-search") renderGlobalSearch();
});

document.addEventListener("change", event => {
  if (event.target.matches("[data-demo-channel]")) {demoSwitches[event.target.dataset.demoChannel]=event.target.checked;selectedPrivacy="PV04";history.replaceState(null,"","#trazabilidad/PV04");renderTrace();setTimeout(()=>$("#trace-dashboard")?.scrollIntoView({block:"start"}),20);return;}
  if (event.target.id === "activity-category") renderActivities();
  if (event.target.id === "arch-category") {archCategory=event.target.value;renderArchitecture();}
  if (event.target.id === "journey-select") location.hash = `viaje/${event.target.value}`;
});
document.addEventListener("submit", event => event.preventDefault());
document.addEventListener("keydown", event => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {event.preventDefault(); openSearch();}
  if (event.key === "Escape") {if ($("#search-dialog").open) $("#search-dialog").close(); if ($("#source-dialog").open) $("#source-dialog").close();}
});
[$("#search-dialog"), $("#source-dialog")].forEach(dialog => dialog.addEventListener("click", event => {if (event.target === dialog) dialog.close();}));
window.addEventListener("hashchange", navigate);

function init() {
  try {const saved = localStorage.getItem("cuidado-theme"); if (["light","dark"].includes(saved)) document.documentElement.dataset.theme = saved;} catch (_) {}
  $("#theme-toggle").textContent = document.documentElement.dataset.theme === "dark" ? "Tema claro" : "Tema oscuro";
  renderHome(); renderConfigurator(); renderActivities(); renderPermits(); renderJourney(); renderTrace(); renderRoute(); renderProperty(); renderArchitecture(); renderModels(); renderQuality(); renderSources();
  matchMedia("(max-width:980px)").addEventListener("change", () => setMenu(false));
  navigate();
}
init();

})();
