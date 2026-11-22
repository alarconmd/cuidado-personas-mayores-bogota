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
journey, route, quality = load("viaje_"), load("ruta.json"), load("calidad.json")
presets, sources = load("escenarios.json"), load("fuentes_") + load("referentes_")
dimensions, costs = load("dimensiones_"), load("costos_")
meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
ids = [x["id"] for group in [activities, permits, journey, route, quality, presets, dimensions, costs, sources] for x in group]
if len(ids) != len(set(ids)): errors.append("Hay identificadores duplicados")
if {x["id"] for x in dimensions} != {f"D{i:02d}" for i in range(1,68)}: errors.append("La secuencia D01–D67 está incompleta")
if {x["id"] for x in costs} != {f"C{i:02d}" for i in range(1,54)}: errors.append("La secuencia C01–C53 está incompleta")
source_ids, permit_ids = {x["id"] for x in sources}, {x["id"] for x in permits}
expected = [(activities, 30, "actividades"), (permits, 20, "controles"), (journey, 16, "fases"), (route, 8, "ruta"), (quality, 12, "indicadores"), (dimensions, 67, "dimensiones"), (costs, 53, "partidas"), (sources, 77, "fuentes")]
for rows, count, name in expected:
    if len(rows) != count: errors.append(f"{name}: {len(rows)} != {count}")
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
for marker in ["/*__ESTILOS__*/", "/*__DATOS__*/", "/*__INFORME__*/", "/*__APLICACION__*/", "/*__ARQUITECTURA__", "__CONTINUA__", "__MAS_VISTAS__"]:
    if marker in index: errors.append(f"Marcador sin resolver {marker}")
if re.search(r'<script[^>]+src=', index): errors.append("El explorador depende de JavaScript externo")
if re.search(r'<link[^>]+stylesheet', index): errors.append("El explorador depende de CSS externo")
if len(report.split()) < 10000: errors.append("Informe insuficientemente desarrollado")
for phrase in ["Resolución Conjunta 1989", "Resolución 2080", "Resolución 1644", "Decreto 1538 de 2005", "dos personas", "NTC 5017", "NTC 4960", "0,85 × 1,20 m", "1,5 kN", "Anexo G"]:
    if phrase not in report: errors.append(f"Falta contenido crítico: {phrase}")
for bad in ["Decreto 1538 de 2020", "Resolución 0486 de 2018 — accesibilidad", "ant quemadura", "órte sis"]:
    if bad in report: errors.append(f"Referencia incorrecta: {bad}")
for filename, expected_rows in [("matriz_actividades.csv", 30), ("ruta_cumplimiento.csv", 20), ("fuentes.csv", 77), ("matriz_dimensiones.csv", 67), ("presupuesto_adecuacion.csv", 53)]:
    with (ROOT / filename).open(encoding="utf-8-sig") as handle:
        if len(list(csv.DictReader(handle))) != expected_rows: errors.append(f"Filas incorrectas en {filename}")
if "--final" in sys.argv and not (ROOT / "Informe_Cuidado_Personas_Mayores_Bogota_21NOV2026.pdf").exists():
    errors.append("Falta el PDF final")
notes.append(f"{len(report):,} caracteres; {len(report.split()):,} palabras; {len(index):,} bytes de sitio")
if errors:
    print("ERRORES:"); print("\n".join(f"- {e}" for e in errors)); sys.exit(1)
print("VALIDACIÓN OK"); print("\n".join(notes)); print(f"Referencias únicas: {len(ids)}; fuentes: {len(source_ids)}; controles: {len(permit_ids)}")
