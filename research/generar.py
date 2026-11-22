"""Genera informe Markdown/HTML, explorador autocontenido y CSV desde una sola fuente."""
from __future__ import annotations
import csv, html, json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESEARCH = ROOT / "research"


def load(prefix: str) -> list:
    items = []
    paths = [DATA / prefix] if prefix.endswith(".json") else sorted(DATA.glob(f"{prefix}*.json"))
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        items.extend(payload if isinstance(payload, list) else [payload])
    return items


def slug(text: str) -> str:
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")[:80]


def by_id(items: list) -> list:
    return sorted(items, key=lambda x: (x["id"][0], int(x["id"][1:]) if x["id"][1:].isdigit() else 0))


def inline(text: str) -> str:
    value = html.escape(text)
    value = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', value)
    value = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
    value = re.sub(r"\[([NRM]\d{2})\]", r'<a class="cite" href="#fuente-\1" data-source="\1" aria-label="Abrir fuente \1">[\1]</a>', value)
    return value


def md_to_html(markdown: str) -> str:
    out, paragraph, items, mode, table = [], [], [], None, []
    def flush_paragraph():
        nonlocal paragraph
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>"); paragraph = []
    def flush_list():
        nonlocal mode, items
        if items:
            out.append(f"<{mode}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{mode}>")
        mode, items = None, []
    def flush_table():
        nonlocal table
        if table:
            head="".join(f"<th scope=\"col\">{inline(x)}</th>" for x in table[0])
            body="".join("<tr>"+"".join(f"<td>{inline(x)}</td>" for x in row)+"</tr>" for row in table[1:])
            out.append(f'<div class="table-scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        table=[]
    for raw in markdown.splitlines():
        line = raw.strip()
        if line.startswith("|") and line.endswith("|"):
            flush_paragraph(); flush_list()
            cells=[x.strip() for x in line[1:-1].split("|")]
            if not all(re.fullmatch(r":?-{3,}:?",x) for x in cells): table.append(cells)
            continue
        flush_table()
        if not line:
            flush_paragraph(); flush_list(); continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_paragraph(); flush_list()
            level, title = len(heading.group(1)), heading.group(2)
            source_heading = re.match(r"^([NRM]\d{2})\s+—", title)
            anchor = f"fuente-{source_heading.group(1)}" if source_heading else slug(title)
            out.append(f'<h{level} id="{anchor}">{inline(title)}</h{level}>'); continue
        bullet, number = re.match(r"^[-*]\s+(.+)$", line), re.match(r"^\d+\.\s+(.+)$", line)
        if bullet or number:
            flush_paragraph()
            wanted = "ul" if bullet else "ol"
            if mode and mode != wanted: flush_list()
            mode = wanted; items.append((bullet or number).group(1)); continue
        if line.startswith(">"):
            flush_paragraph(); flush_list(); out.append(f"<blockquote>{inline(line[1:].strip())}</blockquote>"); continue
        flush_list(); paragraph.append(line)
    flush_paragraph(); flush_list(); flush_table()
    return "\n".join(out)

def appendix_md(ctx: dict) -> str:
    parts = ["# Anexo A. Matriz de actividades y frontera sanitaria\n"]
    for x in ctx["activities"]:
        parts += [f'## {x["id"]} — {x["nombre"]}\n', f'**Clasificación:** {x["nivel"]}. **Categoría:** {x["categoria"]}.', x["resumen"], f'**Límite:** {x["limite"]}', f'**Diseño recomendado:** {x["diseno"]}', f'**Fuentes:** {" ".join("[" + i + "]" for i in x["fuentes"])}\n']
    parts.append("# Anexo B. Trámites, permisos y controles\n")
    for x in ctx["permits"]:
        parts += [f'## {x["id"]} — {x["nombre"]}\n', f'**Estado:** {x["estado"]}. **Autoridad:** {x["autoridad"]}.', f'**Cuándo aplica:** {x["cuando"]}', "**Paso a paso:**"]
        parts += [f"{i}. {step}" for i, step in enumerate(x["pasos"], 1)]
        parts += [f'**Evidencia:** {x["evidencia"]}', f'**Página oficial:** [Abrir trámite o fuente]({x["pagina"]})', f'**Fuentes:** {" ".join("[" + i + "]" for i in x["fuentes"])}']
        if x.get("nota"): parts.append(f'**Nota:** {x["nota"]}')
        parts.append("")
    parts.append("# Anexo C. Viaje del cliente\n")
    for x in ctx["journey"]:
        parts += [f'## {x["fase"]}\n', f'**Promesa:** {x["promesa"]}', f'**Acciones:** {x["acciones"]}', f'**Obligaciones:** {x["obligaciones"]}', f'**Evidencias:** {x["artefactos"]}', f'**Alertas:** {x["alertas"]}\n']
    parts.append("# Anexo D. Indicadores de calidad\n")
    for x in ctx["quality"]:
        parts += [f'## {x["id"]} — {x["nombre"]}\n', f'**Fórmula:** {x["formula"]}', f'**Lectura:** {x["lectura"]}', f'**Tipo:** {x["tipo"]}\n']
    parts.append("# Anexo E. Fuentes normativas, trámites y modelos\n")
    for x in ctx["sources"]:
        parts += [f'## {x["id"]} — {x["titulo"]}\n', f'**Emisor/año:** {x["emisor"]}, {x["anio"]}. **Tipo:** {x["tipo"]}.', x["alcance"], f'**Vigencia/lectura:** {x["vigencia"]}', f'**URL oficial:** [{x["url"]}]({x["url"]})\n']
    parts.append("# Anexo F. Matriz de dimensiones y verificación arquitectónica\n")
    for x in ctx["dimensions"]:
        parts += [f'## {x["id"]} — {x["elemento"]}\n', f'**Categoría:** {x["categoria"]}. **Estatus:** {x["estatus"]}. **Aplica:** {x["aplica"]}.', f'**Cota / exigencia:** {x["valor"]}', x["requisito"], f'**Referencia:** {x["referencia"]}', f'**Verificación:** {x["verificacion"]}', f'**Fuentes:** {" ".join("[" + i + "]" for i in x["fuentes"])}\n']
    parts.append("# Anexo G. Partidas para costeo de adecuación\n")
    for x in ctx["costs"]:
        parts += [f'## {x["id"]} — {x["partida"]}\n', f'**Capítulo:** {x["capitulo"]}. **Unidad:** {x["unidad"]}. **Condición:** {x["condicion"]}.', f'**Regla inicial:** base {x["base"]} × factor {x["factor"]}; la cantidad se ajusta al proyecto.', x["nota"]]
    return "\n\n".join(parts)


def main() -> None:
    ctx = {"meta": json.loads((DATA / "meta.json").read_text(encoding="utf-8")), "activities": load("actividades_"), "permits": load("permisos_"), "journey": load("viaje_"), "route": load("ruta.json") + load("ruta_"), "quality": load("calidad.json") + load("calidad_"), "presets": load("escenarios.json"), "dimensions": by_id(load("dimensiones_")), "costs": by_id(load("costos_")), "sources": by_id(load("fuentes_") + load("referentes_")), "differentiators": by_id(load("diferenciacion.json")), "privacy": by_id(load("perfiles_privacidad.json")), "modules": by_id(load("modulos_trazabilidad_")), "digitalJourney": sorted(load("recorrido_digital_"),key=lambda x:x["orden"]), "demoEvents": load("eventos_demo.json")}
    narrative = "\n\n".join(p.read_text(encoding="utf-8") for p in sorted((ROOT / "reporte").glob("*.md")))
    full_md = narrative + "\n\n" + appendix_md(ctx)
    (ROOT / "INFORME_NORMATIVO.md").write_text(full_md, encoding="utf-8")
    report_html = md_to_html(full_md)
    data_json = json.dumps(ctx, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (RESEARCH / "plantilla.html").read_text(encoding="utf-8")
    app = (RESEARCH / "aplicacion.js").read_text(encoding="utf-8").replace("/*__ARQUITECTURA__*/", (RESEARCH / "arquitectura.js").read_text(encoding="utf-8")).replace("/*__TRAZABILIDAD__*/", (RESEARCH / "trazabilidad.js").read_text(encoding="utf-8"))
    styles = (RESEARCH / "estilos.css").read_text(encoding="utf-8") + "\n" + (RESEARCH / "arquitectura.css").read_text(encoding="utf-8") + "\n" + (RESEARCH / "trazabilidad.css").read_text(encoding="utf-8")
    page = page.replace("/*__ESTILOS__*/", styles).replace("/*__DATOS__*/", data_json).replace("/*__INFORME__*/", report_html).replace("/*__APLICACION__*/", app)
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    doc_css = (RESEARCH / "documento.css").read_text(encoding="utf-8")
    doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Informe normativo — Cuidado mayor Bogotá</title><link rel="icon" href="data:,"><style>{doc_css}</style></head><body><main>{report_html}</main></body></html>'
    (ROOT / "documento.html").write_text(doc, encoding="utf-8")
    exports = [("matriz_actividades.csv", ctx["activities"], ["id", "nombre", "categoria", "nivel", "resumen", "limite", "diseno"]), ("ruta_cumplimiento.csv", ctx["permits"], ["id", "nombre", "estado", "autoridad", "cuando", "evidencia", "pagina"]), ("fuentes.csv", ctx["sources"], ["id", "titulo", "emisor", "anio", "tipo", "vigencia", "url"]), ("matriz_dimensiones.csv", ctx["dimensions"], ["id", "categoria", "elemento", "estatus", "valor", "requisito", "referencia", "aplica", "verificacion"]), ("presupuesto_adecuacion.csv", ctx["costs"], ["id", "capitulo", "partida", "unidad", "base", "factor", "condicion", "nota"]), ("viaje_trazabilidad.csv", ctx["digitalJourney"], ["orden", "id", "titulo", "persona", "familia", "operacion", "evidencia", "decision", "responsable"]), ("modulos_trazabilidad.csv", ctx["modules"], ["id", "nombre", "nivel", "funcion", "tecnologia", "datos", "limite", "verificacion"]), ("perfiles_privacidad.csv", ctx["privacy"], ["id", "nombre", "descripcion", "recoge", "familia", "condiciones", "alternativa"])]
    for name, rows, fields in exports:
        with (ROOT / name).open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore"); writer.writeheader(); writer.writerows(rows)
    print(f"Generados: {len(full_md):,} caracteres; {len(page):,} sitio; {len(ctx['sources'])} fuentes")


if __name__ == "__main__": main()
