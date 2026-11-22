"""Validaciones estructurales y de coherencia. Use --final para exigir PDF."""
from pathlib import Path
import csv, json, re, sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
errors, notes = [], []

def load(prefix):
    rows = []
    paths = [DATA / prefix] if prefix.endswith(".json") else sorted(DATA.glob(f"{prefix}*.json"))
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        rows.extend(payload if isinstance(payload, list) else [payload])
    return rows

activities, permits = load("actividades_"), load("permisos_")
journey, route, quality = load("viaje_"), load("ruta.json") + load("ruta_"), load("calidad.json") + load("calidad_")
presets, sources = load("escenarios.json"), load("fuentes_") + load("referentes_")
dimensions, costs = load("dimensiones_"), load("costos_")
differentiators, privacy = load("diferenciacion.json"), load("perfiles_privacidad.json")
modules, digital, demo = load("modulos_trazabilidad_"), load("recorrido_digital_"), load("eventos_demo.json")
meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
ids = [x["id"] for group in [activities, permits, journey, route, quality, presets, dimensions, costs, sources, differentiators, privacy, modules, digital, demo] for x in group]
if len(ids) != len(set(ids)): errors.append("Hay identificadores duplicados")
if {x["id"] for x in dimensions} != {f"D{i:02d}" for i in range(1,68)}: errors.append("La secuencia D01–D67 está incompleta")
if {x["id"] for x in costs} != {f"C{i:02d}" for i in range(1,66)}: errors.append("La secuencia C01–C65 está incompleta")
if {x["id"] for x in activities} != {f"A{i:02d}" for i in range(1,46)}: errors.append("La secuencia A01–A45 está incompleta")
if {x["id"] for x in digital} != {f"B{i:02d}" for i in range(1,15)}: errors.append("La secuencia B01–B14 está incompleta")
source_ids, permit_ids = {x["id"] for x in sources}, {x["id"] for x in permits}
expected = [(activities, 45, "actividades"), (permits, 24, "controles"), (journey, 16, "fases"), (route, 9, "ruta"), (quality, 24, "indicadores"), (dimensions, 67, "dimensiones"), (costs, 65, "partidas"), (sources, 78, "fuentes"), (differentiators,6,"diferenciadores"),(privacy,4,"privacidad"),(modules,12,"módulos"),(digital,14,"viaje digital"),(demo,12,"eventos demo")]
for rows, count, name in expected:
    if len(rows) != count: errors.append(f"{name}: {len(rows)} != {count}")
for group in [differentiators, privacy, modules, digital]:
    for item in group:
        for ref in item["fuentes"]:
            if ref not in source_ids: errors.append(f'{item["id"]}: fuente inexistente {ref}')
for group in [modules, digital]:
    for item in group:
        for ref in item["permisos"]:
            if ref not in permit_ids: errors.append(f'{item["id"]}: control inexistente {ref}')
if [x["orden"] for x in sorted(digital,key=lambda x:x["orden"])] != list(range(1,15)): errors.append("Orden B01–B14 inválido")
for item in demo:
    if item.get("canal") not in {"base","nutricion","fotografia","caidas","medicamento","ubicacion","clinico"}: errors.append(f'{item["id"]}: canal demo inválido')
for item in differentiators + privacy + modules:
    for field in (["declaracion","ventaja","prueba","limite"] if item in differentiators else ["descripcion","recoge","familia","condiciones","alternativa"] if item in privacy else ["nivel","funcion","tecnologia","datos","limite","verificacion"]):
        if not item.get(field): errors.append(f'{item["id"]}: falta {field}')
for item in activities:
    for ref in item["fuentes"]:
        if ref not in source_ids: errors.append(f'{item["id"]}: fuente inexistente {ref}')
    for ref in item["dispara"]:
        if ref not in permit_ids: errors.append(f'{item["id"]}: control inexistente {ref}')
for item in dimensions:
    for ref in item["fuentes"]:
        if ref not in source_ids: errors.append(f'{item["id"]}: fuente inexistente {ref}')
    for field in ["categoria","elemento","estatus","valor","requisito","referencia","aplica","verificacion"]:
        if not item.get(field): errors.append(f'{item["id"]}: falta {field}')
for item in costs:
    if item.get("base") not in {"fijo","capacidad","banios","duchas","humedos","dormitorios","camasPostradas","puertas","mlPasamanos","mlRampas","tramosEscalera","pisos","area"}: errors.append(f'{item["id"]}: base inválida')
    if not isinstance(item.get("factor"),(int,float)) or item["factor"] < 0: errors.append(f'{item["id"]}: factor inválido')
for item in journey:
    for ref in item["fuentes"]:
        if ref not in source_ids: errors.append(f'{item["id"]}: fuente inexistente {ref}')
    for ref in item["permisos"]:
        if ref not in permit_ids: errors.append(f'{item["id"]}: control inexistente {ref}')
for item in route:
    for ref in item["fuentes"]:
        if ref not in source_ids: errors.append(f'{item["id"]}: fuente inexistente {ref}')
for item in meta["actualizaciones"]:
    if item["fuente"] not in source_ids: errors.append(f'Actualización sin fuente {item["fuente"]}')
for item in sources:
    if not re.match(r"^https?://", item["url"]): errors.append(f'{item["id"]}: URL inválida')
    for field in ["titulo", "emisor", "tipo", "alcance", "vigencia"]:
        if not item.get(field): errors.append(f'{item["id"]}: falta {field}')
for item in permits:
    if not re.match(r"^https?://", item["pagina"]): errors.append(f'{item["id"]}: página inválida')
    if len(item["pasos"]) < 4: errors.append(f'{item["id"]}: menos de cuatro pasos')
for item in presets:
    for key in ["modelo", "area", "metros", "obras", "alimentos", "enfermera", "remoto", "medicamentos", "terapia", "musica", "transporte", "salud", "piscina", "bic"]:
        if key not in item["state"]: errors.append(f'{item["id"]}: falta estado {key}')
index = (ROOT / "index.html").read_text(encoding="utf-8")
report = (ROOT / "INFORME_NORMATIVO.md").read_text(encoding="utf-8")
narrative = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "reporte").glob("*.md"))
for ref in set(re.findall(r"\[([NRM]\d{2})\]", narrative)):
    if ref not in source_ids: errors.append(f"Narrativa con fuente inexistente {ref}")
for marker in ["/*__ESTILOS__*/", "/*__DATOS__*/", "/*__INFORME__*/", "/*__APLICACION__*/", "/*__ARQUITECTURA__", "/*__TRAZABILIDAD__", "__CONTINUA__", "__MAS_VISTAS__"]:
    if marker in index: errors.append(f"Marcador sin resolver {marker}")
if re.search(r'<script[^>]+src=', index): errors.append("El explorador depende de JavaScript externo")
if re.search(r'<link[^>]+stylesheet', index): errors.append("El explorador depende de CSS externo")
if len(report.split()) < 10000: errors.append("Informe insuficientemente desarrollado")
for phrase in ["Resolución Conjunta 1989", "Resolución 2080", "Resolución 1644", "Decreto 1538 de 2005", "dos personas", "NTC 5017", "NTC 4960", "0,85 × 1,20 m", "1,5 kN", "Anexo G", "Cuidado verificable", "RFID", "Resolución 1403", "PV01", "B14", "P24", "C65", "Anexo I"]:
    if phrase not in report: errors.append(f"Falta contenido crítico: {phrase}")
for bad in ["Decreto 1538 de 2020", "Resolución 0486 de 2018 — accesibilidad", "ant quemadura", "órte sis"]:
    if bad in report: errors.append(f"Referencia incorrecta: {bad}")
for filename, expected_rows in [("matriz_actividades.csv", 45), ("ruta_cumplimiento.csv", 24), ("fuentes.csv", 78), ("matriz_dimensiones.csv", 67), ("presupuesto_adecuacion.csv", 65), ("viaje_trazabilidad.csv",14), ("modulos_trazabilidad.csv",12), ("perfiles_privacidad.csv",4)]:
    with (ROOT / filename).open(encoding="utf-8-sig") as handle:
        if len(list(csv.DictReader(handle))) != expected_rows: errors.append(f"Filas incorrectas en {filename}")
if "--final" in sys.argv and not (ROOT / "Informe_Cuidado_Personas_Mayores_Bogota_21NOV2026.pdf").exists():
    errors.append("Falta el PDF final")
notes.append(f"{len(report):,} caracteres; {len(report.split()):,} palabras; {len(index):,} bytes de sitio")
if errors:
    print("ERRORES:"); print("\n".join(f"- {e}" for e in errors)); sys.exit(1)
print("VALIDACIÓN OK"); print("\n".join(notes)); print(f"Referencias únicas: {len(ids)}; fuentes: {len(source_ids)}; controles: {len(permit_ids)}")
