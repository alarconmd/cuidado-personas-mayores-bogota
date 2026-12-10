from __future__ import annotations

from math import ceil
from pathlib import Path
from typing import Sequence

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
PPTX_PATH = ROOT / "Presentacion_Modelo_Negocio_Cuidado_Mayor_Bogota.pptx"
CANVAS_PATH = ROOT / "Business_Model_Canvas_Cuidado_Mayor_Bogota.png"
SW, SH = 13.333, 7.5
DARK, DARK_2, GREEN = "10231E", "18372F", "245B49"
MINT, MINT_2, IVORY, PAPER = "B8F1CD", "DDF7E6", "F5F2E9", "FFFDF8"
INK, MUTED, LINE = "18312A", "5C6D66", "CBD8D0"
AMBER, AMBER_2 = "E9BD72", "FFF0D6"
CORAL, CORAL_2, WHITE = "D9826B", "FBE8E1", "FFFFFF"
HEAD, BODY = "Georgia", "Arial"


def C(value):
    return RGBColor.from_string(value)


def rect(slide, x, y, w, h, fill, line_color=None, radius=True, width=1):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = C(fill)
    if line_color:
        shape.line.color.rgb = C(line_color); shape.line.width = Pt(width)
    else:
        shape.line.fill.background()
    return shape


def line(slide, x1, y1, x2, y2, color=LINE, width=1.0):
    obj = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    obj.line.color.rgb = C(color); obj.line.width = Pt(width)
    return obj


def text(slide, x, y, w, h, value, size=16, color=INK, bold=False,
         font=BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP,
         margin=0.02, italic=False, spacing=1.0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = spacing
    r = p.add_run(); r.text = value
    r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
    r.font.italic = italic; r.font.color.rgb = C(color)
    return box


def rich(slide, x, y, w, h, runs, size=16, color=INK, font=BODY,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.02):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin); tf.vertical_anchor = valign
    p = tf.paragraphs[0]; p.alignment = align
    for item in runs:
        value = item[0]; opts = item[1] if len(item) > 1 else {}
        r = p.add_run(); r.text = value
        r.font.name = opts.get("font", font); r.font.size = Pt(opts.get("size", size))
        r.font.bold = opts.get("bold", False); r.font.italic = opts.get("italic", False)
        r.font.color.rgb = C(opts.get("color", color))
    return box


def bullets(slide, x, y, w, h, items: Sequence[str], size=14, color=INK,
            bullet_color=GREEN, gap=6, leading=1.02):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.01)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(gap); p.line_spacing = leading
        r = p.add_run(); r.text = "• "; r.font.name = BODY
        r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = C(bullet_color)
        r = p.add_run(); r.text = item; r.font.name = BODY
        r.font.size = Pt(size); r.font.color.rgb = C(color)
    return box


def pill(slide, x, y, w, label, fill=MINT_2, color=GREEN, size=10):
    rect(slide, x, y, w, 0.30, fill)
    text(slide, x + 0.06, y + 0.035, w - 0.12, 0.22, label.upper(), size,
         color, True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def base_slide(prs, number, section, dark=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = C(DARK if dark else IVORY)
    text(slide, 0.55, 0.22, 4.4, 0.22, "CUIDADO MAYOR, REGLAS CLARAS", 9,
         MINT if dark else GREEN, True)
    text(slide, 9.4, 0.22, 3.35, 0.22, "BOGOTÁ  ·  CORTE 21 NOV 2026", 8.5,
         "A8BBB2" if dark else MUTED, align=PP_ALIGN.RIGHT)
    line(slide, 0.55, 7.12, 12.78, 7.12, "355148" if dark else LINE, 0.7)
    text(slide, 0.55, 7.20, 9.7, 0.18,
         "Diseño de modelo de negocio  ·  No es concepto jurídico ni autorización",
         7.5, "91A69D" if dark else MUTED)
    text(slide, 11.85, 7.19, 0.9, 0.18, f"{number:02d} / 18", 8,
         MINT if dark else GREEN, True, align=PP_ALIGN.RIGHT)
    return slide


def heading(slide, kicker, title_value, subtitle=None, dark=False, size=27):
    text(slide, 0.55, 0.64, 3.8, 0.23, kicker.upper(), 9.5,
         AMBER if dark else GREEN, True)
    text(slide, 0.55, 0.94, 12.1, 0.60, title_value, size,
         WHITE if dark else INK, True, HEAD)
    if subtitle:
        text(slide, 0.58, 1.55, 11.9, 0.45, subtitle, 12.5,
             "C0D2C9" if dark else MUTED)


def source(slide, value, dark=False):
    text(slide, 0.58, 6.88, 11.9, 0.17, value, 7.2,
         "91A69D" if dark else MUTED)


def card_title(slide, x, y, w, number, title_value, dark=False):
    if number:
        pill(slide, x, y, 0.62, number, AMBER_2 if not dark else DARK_2,
             GREEN if not dark else AMBER, 9)
        text(slide, x + 0.78, y + 0.02, w - 0.78, 0.34, title_value, 15,
             WHITE if dark else INK, True)
    else:
        text(slide, x, y, w, 0.34, title_value, 15,
             WHITE if dark else INK, True)


def add_arrow(slide, x1, y, x2, color=GREEN):
    line(slide, x1, y, x2, y, color, 1.6)
    tri = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x2 - 0.13),
                                 Inches(y - 0.09), Inches(0.18), Inches(0.18))
    tri.fill.solid(); tri.fill.fore_color.rgb = C(color); tri.line.fill.background()


CANVAS_BLOCKS = {
    "partners": ("SOCIOS CLAVE", [
        "IPS REPS: medicamentos, rehabilitación, salud mental, nutrición clínica y telemedicina.",
        "Transporte asistencial, farmacia, laboratorio y segunda red de emergencias.",
        "Alimentos, lavandería, mantenimiento, tecnología y formación.",
        "Seguros y asesoría jurídica, laboral, contable y de datos.",
    ]),
    "activities": ("ACTIVIDADES CLAVE", [
        "Admisión social y plan concertado.",
        "Cuidado diario, alimentación y activación.",
        "Coordinación de red y emergencias.",
        "Registro, auditoría y mejora.",
    ]),
    "resources": ("RECURSOS CLAVE", [
        "Inmueble accesible y autorizado.",
        "Directora técnica, equipo y suplencias.",
        "Protocolos, SG-SST y contratos.",
        "Plataforma de trazabilidad y red verificada.",
    ]),
    "value": ("PROPUESTAS DE VALOR", [
        "Autonomía, dignidad y continuidad del cuidado cotidiano.",
        "Cuidado verificable: responsable, hora, resultado y siguiente paso.",
        "Privacidad elegida, alternativa no digital y revocación.",
        "Nutrición y custodia farmacéutica comprensibles.",
        "Salud externa coordinada sin ocultar quién presta y responde.",
    ]),
    "relationships": ("RELACIÓN CON CLIENTES", [
        "Plan individual y metas elegidas.",
        "Equipo identificable y entrega de turno.",
        "Reporte diario autorizado y revisión periódica.",
        "PQR accesible, apoyos y participación real.",
    ]),
    "channels": ("CANALES", [
        "Visita, teléfono y web accesibles.",
        "Red local y remisiones sin promesas clínicas.",
        "Demostración sintética del cuidado verificable.",
        "Contratos institucionales como fase posterior.",
    ]),
    "segments": ("SEGMENTOS DE CLIENTES", [
        "Personas mayores con necesidades sociales compatibles con la capacidad real.",
        "Familias autorizadas que necesitan información útil, no vigilancia total.",
        "Centro día como entrada; residencia después de probar noche y evacuación.",
        "Convenios institucionales posteriores; asistencia médica continua siempre resuelta.",
    ]),
    "costs": ("ESTRUCTURA DE COSTOS", [
        "Planta y suplencias  ·  inmueble y adecuación  ·  alimentación, aseo y lavandería",
        "Tecnología, soporte y ciberseguridad  ·  red externa  ·  seguros, calidad y autorizaciones",
    ]),
    "revenues": ("FUENTES DE INGRESOS", [
        "Tarifa recurrente de centro día o residencia  ·  módulos sociales opcionales con precio explícito",
        "Contratos institucionales futuros  ·  terceros facturados transparentemente; sin ocultar honorarios sanitarios",
    ]),
}


def pil_font(size, bold=False, head=False):
    name = ("georgiab" if bold else "georgia") if head else ("arialbd" if bold else "arial")
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / f"{name}.ttf"), size)


def wrap_px(draw, value, font, max_width):
    words = value.split()
    rows, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if current and draw.textlength(trial, font=font) > max_width:
            rows.append(current); current = word
        else:
            current = trial
    if current:
        rows.append(current)
    return rows


def png_card(draw, box, key, fill=PAPER, body_size=40):
    x, y, w, h = box
    title_value, items = CANVAS_BLOCKS[key]
    draw.rounded_rectangle((x, y, x + w, y + h), radius=24, fill=f"#{fill}")
    draw.rounded_rectangle((x + 28, y + 30, x + 38, y + 78), radius=5, fill=f"#{GREEN}")
    draw.text((x + 58, y + 29), title_value, font=pil_font(35, True), fill=f"#{GREEN}")
    available = h - 135
    size = body_size
    while size >= 30:
        font = pil_font(size)
        wrapped = [wrap_px(draw, item, font, w - 118) for item in items]
        total = sum(len(rows) * (size + 10) + 19 for rows in wrapped)
        if total <= available:
            break
        size -= 2
    font = pil_font(size)
    cy = y + 112
    for rows in wrapped:
        draw.ellipse((x + 34, cy + 14, x + 46, cy + 26), fill=f"#{AMBER}")
        for row in rows:
            draw.text((x + 64, cy), row, font=font, fill=f"#{INK}")
            cy += size + 10
        cy += 19


def generate_canvas():
    image = Image.new("RGB", (3840, 2160), f"#{IVORY}")
    draw = ImageDraw.Draw(image)
    draw.text((112, 58), "CUIDADO MAYOR, REGLAS CLARAS", font=pil_font(30, True), fill=f"#{GREEN}")
    draw.text((110, 112), "Business Model Canvas", font=pil_font(82, True, True), fill=f"#{INK}")
    draw.text((1820, 142), "Bogotá  ·  Modelo social + red sanitaria externa  ·  v1.0",
              font=pil_font(31), fill=f"#{MUTED}")
    draw.text((112, 224), "Cuidado verificable con privacidad elegida",
              font=pil_font(39, True), fill=f"#{GREEN}")
    main_y, main_h, col_w, gap = 310, 1310, 704, 24
    xs = [112 + i * (col_w + gap) for i in range(5)]
    half = (main_h - 36) // 2
    png_card(draw, (xs[0], main_y, col_w, main_h), "partners")
    png_card(draw, (xs[1], main_y, col_w, half), "activities", body_size=38)
    png_card(draw, (xs[1], main_y + half + 36, col_w, half), "resources", body_size=38)
    png_card(draw, (xs[2], main_y, col_w, main_h), "value", fill=MINT_2)
    png_card(draw, (xs[3], main_y, col_w, half), "relationships", body_size=38)
    png_card(draw, (xs[3], main_y + half + 36, col_w, half), "channels", body_size=38)
    png_card(draw, (xs[4], main_y, col_w, main_h), "segments")
    bottom_y, bottom_h = 1660, 350
    png_card(draw, (112, bottom_y, 1798, bottom_h), "costs", fill=AMBER_2, body_size=34)
    png_card(draw, (1930, bottom_y, 1798, bottom_h), "revenues", fill=MINT_2, body_size=34)
    draw.text((112, 2055),
              "Autoridades no son socios comerciales. Las actividades sanitarias exigen prestador, servicio y modalidad verificables.",
              font=pil_font(27), fill=f"#{MUTED}")
    draw.text((112, 2100),
              "Fuente: informe normativo y explorador v1.2 · 21 NOV 2026 · Diseño preoperativo; no certifica viabilidad.",
              font=pil_font(25), fill=f"#{MUTED}")
    image.save(CANVAS_PATH, optimize=True)
    return image


def slide_01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = C(DARK)
    text(s, 0.62, 0.38, 5.2, 0.25, "CUIDADO MAYOR, REGLAS CLARAS", 10, MINT, True)
    pill(s, 0.62, 1.03, 2.95, "Presentación ejecutiva · v1.0", DARK_2, AMBER, 9)
    text(s, 0.62, 1.56, 7.5, 2.15,
         "Cuidado que se puede\nverificar. Privacidad que\nse puede elegir.",
         36, WHITE, True, HEAD, spacing=0.93)
    text(s, 0.67, 4.00, 6.85, 0.83,
         "Modelo de negocio para un centro social en Bogotá,\ncon planta por fases y servicios sanitarios externos coordinados.",
         16, "C5D7CE")
    rect(s, 0.62, 5.20, 6.75, 0.88, DARK_2, "355148")
    text(s, 0.88, 5.43, 6.25, 0.43,
         "AUTONOMÍA  +  EVIDENCIA  +  RED  +  CONTINUIDAD", 13, MINT, True,
         align=PP_ALIGN.CENTER)
    for y, num, label, detail in [
        (1.38, "01", "CUIDAR", "Vida diaria con dignidad"),
        (2.78, "02", "VERIFICAR", "Qué ocurrió y qué sigue"),
        (4.18, "03", "COORDINAR", "Centro · familia · IPS"),
    ]:
        rect(s, 8.25, y, 4.25, 1.08, DARK_2, "355148")
        pill(s, 8.50, y + 0.22, 0.62, num, GREEN, MINT, 9)
        text(s, 9.35, y + 0.18, 2.75, 0.30, label, 16, WHITE, True)
        text(s, 9.35, y + 0.56, 2.75, 0.26, detail, 11, "B8CBC2")
    line(s, 0.62, 6.76, 12.5, 6.76, "355148", 0.8)
    text(s, 0.62, 6.91, 8.7, 0.22,
         "BUSINESS MODEL CANVAS  ·  PERSONAS POR FASE  ·  HABILITACIÓN", 8.5, AMBER, True)
    text(s, 10.15, 6.91, 2.35, 0.22, "21 NOVIEMBRE 2026", 8.5, "A8BBB2", align=PP_ALIGN.RIGHT)


def slide_02(prs):
    s = base_slide(prs, 2, "Tesis")
    heading(s, "01 · Decisión ejecutiva", "Un núcleo social; tres decisiones de crecimiento",
            "La ventaja no es simular una IPS: es gobernar mejor el cuidado y coordinar una red verificable.")
    rect(s, 0.58, 2.08, 12.16, 0.83, DARK)
    text(s, 0.85, 2.29, 11.62, 0.40,
         "“Hacer visible la calidad sin hacer invisible a la persona.”",
         21, MINT, True, HEAD, align=PP_ALIGN.CENTER)
    cards = [
        (0.58, "01", "ENTRAR", "Centro día social", ["Cuidado cotidiano y alimentación.", "Directora técnica y red externa.", "Admisiones compatibles con planta y predio."]),
        (4.75, "02", "CRECER", "Residencia supervisada", ["Solo tras autorización y demanda.", "Planta nocturna y evacuación probadas.", "Mínimo legal: nunca una persona sola."]),
        (8.92, "03", "COMPLEMENTAR", "Salud mediante red", ["REPS/ReTHUS y contratos verificados.", "Historia clínica y responsabilidad del prestador.", "Sin administrar medicamentos como cuidador."]),
    ]
    for x, num, tag, ttl, its in cards:
        rect(s, x, 3.25, 3.82, 2.90, PAPER, LINE)
        pill(s, x + 0.24, 3.49, 0.58, num, MINT_2, GREEN, 9)
        text(s, x + 0.98, 3.53, 2.5, 0.20, tag, 9, GREEN, True)
        text(s, x + 0.24, 4.02, 3.3, 0.42, ttl, 18, INK, True, HEAD)
        bullets(s, x + 0.24, 4.61, 3.25, 1.25, its, 11.5, gap=6)
    source(s, "Fuentes: Ley 1315 [N03] · Resolución 3100 [N22] · Informe, decisiones 14.5 y 16.6.")


def slide_03(prs):
    s = base_slide(prs, 3, "Necesidades")
    heading(s, "02 · Trabajo por resolver", "Empieza por las necesidades, no por los dispositivos",
            "Cada módulo responde a una necesidad humana, tiene un responsable y produce una evidencia comprensible.")
    items = [
        ("01", "Autonomía", "Elegir rutinas, apoyos, visitas y privacidad; revocar sin perder el cuidado base."),
        ("02", "Seguridad", "Planta suficiente, transferencias seguras, alertas verificadas y evacuación asistida."),
        ("03", "Nutrición", "Distinguir plan, lote, porción servida, consumo y sobrante; escalar cambios de deglución."),
        ("04", "Medicamentos", "Custodia y conciliación; preparación y administración por el prestador competente."),
        ("05", "Conexión", "Participación, propósito y comunicación familiar autorizada sin exponer a terceros."),
        ("06", "Continuidad", "Entrega de turno, recomendaciones externas cerradas y siguiente paso visible."),
    ]
    for i, (num, ttl, body) in enumerate(items):
        col, row = i % 3, i // 3
        x, y = 0.58 + col * 4.17, 2.05 + row * 2.17
        rect(s, x, y, 3.82, 1.82, PAPER, LINE)
        pill(s, x + 0.22, y + 0.20, 0.58, num, AMBER_2, GREEN, 9)
        text(s, x + 0.98, y + 0.19, 2.55, 0.35, ttl, 17, INK, True, HEAD)
        text(s, x + 0.22, y + 0.73, 3.34, 0.78, body, 11.7, MUTED)
    source(s, "Fuentes: Ley 1996 [N06] · Ley 1315 [N03] · matriz V01–V06 · módulos T01–T12.")


def slide_04(prs):
    s = base_slide(prs, 4, "Sistema operativo")
    heading(s, "03 · Cómo funciona", "El modelo es un sistema de coordinación",
            "La tecnología documenta el flujo; las personas ejecutan, verifican y responden.")
    steps = [
        ("01", "ADMITIR", "Alcance y capacidad"), ("02", "CONCERTAR", "Plan y autorizaciones"),
        ("03", "CUIDAR", "Persona y resultado"), ("04", "VERIFICAR", "Registro y realidad"),
        ("05", "COORDINAR", "Familia, IPS y red"), ("06", "APRENDER", "Auditar y ajustar"),
    ]
    for i, (num, ttl, sub) in enumerate(steps):
        x = 0.58 + i * 2.04
        rect(s, x, 2.12, 1.72, 1.38, MINT_2 if i in (0, 2, 4) else PAPER, LINE)
        text(s, x + 0.15, 2.28, 0.45, 0.25, num, 10, GREEN, True)
        text(s, x + 0.15, 2.70, 1.43, 0.24, ttl, 11.5, INK, True)
        text(s, x + 0.15, 3.04, 1.43, 0.28, sub, 9.2, MUTED)
        if i < 5:
            add_arrow(s, x + 1.75, 2.82, x + 1.99, GREEN)
    actors = [
        (0.58, "PERSONA MAYOR", "Decide, participa y recibe apoyos", "No es un objeto de vigilancia ni una historia clínica ambulante."),
        (4.75, "FAMILIA AUTORIZADA", "Recibe información útil y fecha de corte", "Ve novedades y próximos pasos; el dashboard no es emergencia."),
        (8.92, "OPERADOR + RED", "Cumplen funciones separadas y trazables", "El centro gobierna el cuidado social; la IPS responde por salud."),
    ]
    for x, ttl, value, detail in actors:
        rect(s, x, 3.94, 3.82, 2.10, DARK if x == 0.58 else PAPER,
             None if x == 0.58 else LINE)
        text(s, x + 0.24, 4.20, 3.25, 0.23, ttl, 10, AMBER if x == 0.58 else GREEN, True)
        text(s, x + 0.24, 4.66, 3.25, 0.60, value, 15, WHITE if x == 0.58 else INK, True, HEAD)
        text(s, x + 0.24, 5.30, 3.25, 0.48, detail, 10.5, "C0D2C9" if x == 0.58 else MUTED)
    source(s, "Fuente: informe, capítulos 11 y 14 · viaje digital B01–B14 · matriz V01–V06.")


def draw_table(slide, x, y, widths, row_heights, data, font_size=10,
               header_fill=DARK, header_color=WHITE, first_bold=True):
    cy = y
    for r, row in enumerate(data):
        cx = x
        rh = row_heights[r] if isinstance(row_heights, (list, tuple)) else row_heights
        for c, value in enumerate(row):
            fill = header_fill if r == 0 else (PAPER if r % 2 else MINT_2)
            rect(slide, cx, cy, widths[c], rh, fill, IVORY, radius=False, width=0.5)
            text(slide, cx + 0.08, cy + 0.05, widths[c] - 0.16, rh - 0.10, value,
                 font_size if r else font_size - 0.2,
                 header_color if r == 0 else INK,
                 r == 0 or (first_bold and c == 0),
                 valign=MSO_ANCHOR.MIDDLE, margin=0.01, spacing=0.96)
            cx += widths[c]
        cy += rh
    return cy


def slide_05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(str(CANVAS_PATH), 0, 0, width=Inches(SW), height=Inches(SH))


def slide_06(prs):
    s = base_slide(prs, 6, "Portafolio")
    heading(s, "05 · Oferta e ingresos", "Vender certeza sobre el alcance",
            "La tarifa base, los opcionales sociales y los servicios de terceros se cotizan sin ambigüedad.")
    cards = [
        (0.58, "BASE", "Centro día", "Ingreso recurrente", ["Plan social y cuidados diarios.", "Alimentación y activación.", "Registro y reporte autorizado.", "Precio según modalidad y dependencia."]),
        (4.75, "EXPANSIÓN", "Residencia", "Ingreso recurrente", ["Pernocta social y planta nocturna.", "Habitación, lavandería y continuidad.", "Revisión de tarifa por dependencia.", "Solo después de autorización y prueba."]),
        (8.92, "RED EXTERNA", "Salud coordinada", "Contrato separado", ["Medicamentos, terapias y telemedicina.", "Nutrición clínica y pruebas indicadas.", "Prestador, precio y responsable visibles.", "No mezclar honorarios en un todo incluido."]),
    ]
    for x, tag, ttl, rev, its in cards:
        rect(s, x, 2.04, 3.82, 3.42, PAPER, LINE)
        pill(s, x + 0.24, 2.28, 1.28, tag, MINT_2 if tag != "RED EXTERNA" else AMBER_2, GREEN, 8.5)
        text(s, x + 0.24, 2.82, 3.3, 0.40, ttl, 20, INK, True, HEAD)
        text(s, x + 0.24, 3.27, 3.3, 0.23, rev.upper(), 8.5, GREEN, True)
        bullets(s, x + 0.24, 3.72, 3.26, 1.47, its, 10.8, gap=5)
    rect(s, 0.58, 5.72, 12.16, 0.68, DARK)
    text(s, 0.84, 5.91, 3.55, 0.25, "BASE + MÓDULOS SOCIALES", 10.5, MINT, True, align=PP_ALIGN.CENTER)
    text(s, 4.75, 5.91, 3.55, 0.25, "+ CONTRATOS INSTITUCIONALES", 10.5, MINT, True, align=PP_ALIGN.CENTER)
    text(s, 8.75, 5.91, 3.55, 0.25, "+ TERCEROS TRANSPARENTES", 10.5, AMBER, True, align=PP_ALIGN.CENTER)
    source(s, "Fuentes: informe, capítulos 9 y 10.6 · Ley 1480, matriz anuncio–prueba · escenarios del explorador.")


def slide_07(prs):
    s = base_slide(prs, 7, "Admisión")
    heading(s, "06 · Segmentos y elegibilidad", "Crecer sin exceder la capacidad de cuidado",
            "La admisión es una decisión de seguridad y compatibilidad, no solo una venta de cupo.")
    groups = [
        (0.58, "ENCAJE INICIAL", MINT_2, GREEN, ["Necesidades sociales y de vida diaria.", "Autonomía o dependencia compatible con planta y ayudas.", "Plan, red y evacuación disponibles.", "Persona y familia comprenden alcance y exclusiones."]),
        (4.75, "ADMISIÓN CONDICIONADA", AMBER_2, "8A5B16", ["Alta dependencia o transferencias con dos personas.", "Administración de medicamentos o rehabilitación.", "Cambios cognitivos, deglución o salud mental.", "Requiere evaluación, recursos y responsables antes de ingresar."]),
        (8.92, "NO ACTIVAR SIN REDISEÑO", CORAL_2, "9B4636", ["Asistencia médica continua no resuelta.", "Hospitalización domiciliaria sin servicio y concepto.", "Monitoreo encubierto solicitado por terceros.", "Cupo por encima de planta, evacuación o autorización."]),
    ]
    for x, ttl, fill, accent, its in groups:
        rect(s, x, 2.06, 3.82, 3.98, fill, None)
        text(s, x + 0.25, 2.35, 3.25, 0.25, ttl, 10, accent, True)
        line(s, x + 0.25, 2.78, x + 3.52, 2.78, accent, 1.2)
        bullets(s, x + 0.25, 3.08, 3.25, 2.45, its, 12, INK, accent, gap=10)
    rect(s, 0.58, 6.25, 12.16, 0.40, PAPER, LINE)
    text(s, 0.80, 6.34, 11.72, 0.20,
         "Regla comercial: admitido · admitido con ajustes · lista de espera · no viable por alcance o seguridad.",
         10, GREEN, True, align=PP_ALIGN.CENTER)
    source(s, "Fuentes: Ley 1315, art. 3 [N03] · informe 3.4 y 9.3 · valoración social y criterios de ingreso.")


def slide_08(prs):
    s = base_slide(prs, 8, "Interdependencias")
    heading(s, "07 · Valor agregado", "Las interdependencias convierten servicios en resultados",
            "El valor aparece en la interfaz: una buena acción aislada puede fallar si nadie cierra la siguiente.")
    data = [
        ["NECESIDAD", "NÚCLEO PROPIO", "INTERDEPENDENCIA", "EVIDENCIA PARA LA PERSONA"],
        ["Higiene y transferencias", "Cuidadores, protocolos y baños accesibles.", "Rehabilitación externa si hay finalidad terapéutica.", "Plan, competencia observada y resultado del cuidado."],
        ["Alimentación", "Cocina, textura indicada, posición y ayuda.", "Proveedor + nutrición clínica externa cuando aplique.", "Lote, servido, consumo/método, sobrante y alerta."],
        ["Medicamentos", "Custodia condicionada y recordatorio limitado.", "Farmacia/IPS: preparación y administración.", "Conciliación, diferencias y registro del prestador."],
        ["Movilidad y cognición", "Activación, participación y rutinas elegidas.", "Rehabilitación y salud mental según evaluación.", "Meta elegida y recomendación externa cerrada."],
        ["Caídas y seguridad", "Planta, rondas, entorno y verificación humana.", "Sensor opcional + IPS/123 + transporte.", "Acuse, actuación, cierre y simulacro."],
        ["Familia y privacidad", "Consentimiento, apoyos, PQR y canal no digital.", "Plataforma, encargados y destinatarios autorizados.", "Acceso por alcance, revocación y fecha de corte."],
    ]
    draw_table(s, 0.58, 2.02, [2.02, 3.05, 3.45, 3.64],
               [0.40] + [0.68] * 6, data, 9.5)
    source(s, "Fuentes: informe 3, 7.3, 11 y 14 · T01–T12 · K06, K15, K18, K20 y K21.")


def slide_09(prs):
    s = base_slide(prs, 9, "Red de cuidado", dark=True)
    heading(s, "08 · Arquitectura de valor", "La persona está en el centro; la responsabilidad no se difumina",
            "Cada nodo aporta una capacidad distinta. La coordinación conecta, pero no transfiere obligaciones por decreto.", dark=True, size=25)
    cx, cy = 6.67, 4.05
    endpoints = [(3.85, 2.70), (9.45, 2.70), (3.85, 4.70), (9.45, 4.70), (5.80, 5.65), (7.55, 5.65)]
    for ex, ey in endpoints:
        line(s, cx, cy, ex, ey, "46695D", 1.2)
    nodes = [
        (0.68, 2.16, "CUIDADORES + DIRECTORA", "Cuidado social, supervisión y competencias."),
        (9.45, 2.16, "IPS + FARMACIA", "Evaluación, prescripción, administración e historia clínica."),
        (0.68, 4.18, "ALIMENTACIÓN + PROVEEDORES", "Ingredientes, producción, servicio y mantenimiento."),
        (9.45, 4.18, "FAMILIA AUTORIZADA", "Apoyos, decisiones válidas e información mínima."),
        (2.84, 5.42, "TECNOLOGÍA + DATOS", "Registro, alerta, acceso y contingencia."),
        (7.23, 5.42, "EMERGENCIAS + TRANSPORTE", "123, red contratada, traslado y segunda vía."),
    ]
    for x, y, ttl, body in nodes:
        rect(s, x, y, 3.20, 1.04, DARK_2, "46695D")
        text(s, x + 0.18, y + 0.16, 2.85, 0.22, ttl, 9.5, AMBER, True)
        text(s, x + 0.18, y + 0.49, 2.85, 0.38, body, 9.8, "C0D2C9")
    oval = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(5.56), Inches(3.27), Inches(2.22), Inches(1.57))
    oval.fill.solid(); oval.fill.fore_color.rgb = C(MINT); oval.line.fill.background()
    text(s, 5.77, 3.62, 1.80, 0.70, "PERSONA\nMAYOR", 19, DARK, True, HEAD,
         align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    text(s, 4.23, 6.55, 4.90, 0.20, "COORDINAR ≠ CONFUNDIR RESPONSABLES", 9, MINT, True, align=PP_ALIGN.CENTER)
    source(s, "Fuentes: Resolución 3100 [N22] · Ley 1581 [N32] · informe 14.1–14.3 y matriz RACI.", True)


def slide_10(prs):
    s = base_slide(prs, 10, "Experiencia")
    heading(s, "09 · Viaje del cliente", "14 momentos digitales; cinco actos comprensibles",
            "El recorrido incluye salida y revocación: el modelo no termina cuando se firma el contrato.")
    stages = [
        ("01", "B01–B02", "DESCUBRIR\nY ELEGIR", "Diferencia demostrada y perfil de privacidad concertado.", "Puerta: cotizar sin exigir historia clínica."),
        ("02", "B03–B05", "CONTRATAR\nY PREPARAR", "Contrato modular, línea base y dispositivos aceptados.", "Puerta: responsables y alternativa manual."),
        ("03", "B06–B11", "CUIDAR\nY REPORTAR", "Plan, cuidados, alertas, nutrición, medicamentos y cierre.", "Puerta: omisión crítica activa respuesta."),
        ("04", "B12–B13", "REVISAR\nY CAMBIAR", "Evaluación externa y mayor complejidad cuando proceda.", "Puerta: no activar clínica por preferencia."),
        ("05", "B14", "REVOCAR\nY SALIR", "Transición, pertenencias, accesos, datos y liquidación.", "Puerta: continuidad y cierre verificable."),
    ]
    for i, (num, code, ttl, body, gate) in enumerate(stages):
        x = 0.58 + i * 2.45
        rect(s, x, 2.10, 2.13, 3.96, PAPER if i != 2 else MINT_2, LINE)
        text(s, x + 0.18, 2.30, 0.60, 0.45, num, 24, GREEN, True, HEAD)
        text(s, x + 1.08, 2.38, 0.86, 0.22, code, 9, GREEN, True, align=PP_ALIGN.RIGHT)
        text(s, x + 0.18, 3.05, 1.78, 0.70, ttl, 14, INK, True, HEAD)
        text(s, x + 0.18, 3.92, 1.78, 0.86, body, 10.5, MUTED)
        rect(s, x + 0.14, 5.08, 1.85, 0.69, AMBER_2)
        text(s, x + 0.24, 5.20, 1.65, 0.43, gate, 8.8, "78551F", True)
        if i < 4:
            add_arrow(s, x + 2.15, 4.05, x + 2.39, GREEN)
    rect(s, 0.58, 6.28, 12.16, 0.36, DARK)
    text(s, 0.80, 6.36, 11.72, 0.18,
         "PROMESA TRANSVERSAL  ·  Quién ejecutó · cuándo · qué hizo · qué observó · qué sigue",
         9.5, MINT, True, align=PP_ALIGN.CENTER)
    source(s, "Fuente: Anexo I, viaje integral B01–B14 · navegación J01–J16 ↔ B01–B14 del explorador.")


def slide_11(prs):
    s = base_slide(prs, 11, "Diferenciación", dark=True)
    heading(s, "10 · Confianza y derechos", "Trazabilidad + privacidad = diferenciación defendible",
            "La familia recibe información autorizada; la operación conserva la evidencia necesaria para responder.", dark=True)
    rect(s, 0.58, 2.02, 6.02, 4.52, DARK_2, "355148")
    text(s, 0.84, 2.25, 5.5, 0.24, "SEIS VENTAJAS QUE DEBEN PROBARSE", 10, AMBER, True)
    advantages = [
        ("V01", "Cuidado verificable, no vigilancia"), ("V02", "Privacidad elegida y discreción informada"),
        ("V03", "Nutrición: plan, porción y consumo"), ("V04", "Custodia farmacéutica con responsable"),
        ("V05", "Plan integral que cambia con evidencia"), ("V06", "Complejidad modular con puertas"),
    ]
    for i, (code, label) in enumerate(advantages):
        y = 2.80 + i * 0.55
        pill(s, 0.84, y, 0.63, code, GREEN, MINT, 8)
        text(s, 1.67, y + 0.04, 4.55, 0.24, label, 11.5, WHITE, True)
    rect(s, 6.91, 2.02, 5.83, 4.52, DARK_2, "355148")
    text(s, 7.18, 2.25, 5.25, 0.24, "CUATRO PERFILES, NO UNA CASILLA GENERAL", 10, AMBER, True)
    profiles = [
        ("PV01", "Esencial", "Sin ubicación continua."), ("PV02", "Discreto", "Zonas y posible caída acordadas."),
        ("PV03", "Clínico externo", "Prestador, servicio e historia clínica."), ("PV04", "Personalizado", "Decisiones separadas y revocables."),
    ]
    for i, (code, ttl, detail) in enumerate(profiles):
        y = 2.79 + i * 0.73
        rect(s, 7.16, y, 5.32, 0.60, DARK, "46695D")
        text(s, 7.34, y + 0.11, 0.55, 0.20, code, 8.5, MINT, True)
        text(s, 8.02, y + 0.09, 1.38, 0.22, ttl, 11, WHITE, True)
        text(s, 9.43, y + 0.10, 2.85, 0.33, detail, 9.3, "C0D2C9")
    text(s, 7.18, 5.92, 5.18, 0.36,
         "Demo con datos sintéticos · sin almacenar ni transmitir datos personales.",
         9.5, AMBER, True, align=PP_ALIGN.CENTER)
    source(s, "Fuentes: Ley 1996 [N06] · Ley 1581 [N32] · V01–V06 · PV01–PV04 · T01–T12.", True)


def slide_12(prs):
    s = base_slide(prs, 12, "Habilitación")
    heading(s, "11 · Pregunta regulatoria", "¿Solo cuidado con cuidadores? Aun así hay que autorizar",
            "La respuesta cambia por capa: establecimiento, personas y servicios de salud no son lo mismo.", size=25)
    rect(s, 0.58, 2.00, 12.16, 0.68, AMBER_2)
    rich(s, 0.84, 2.17, 11.60, 0.31, [
        ("SÍ. ", {"bold": True, "color": "805719", "size": 16}),
        ("El cuidado exclusivamente social no elimina la autorización Ley 1315 ni los controles del predio y la operación.", {"size": 13}),
    ])
    cards = [
        (0.58, "01", "ESTABLECIMIENTO", ["Autorización de instalación y funcionamiento.", "Inscripción/concepto sanitario y demás permisos aplicables.", "Uso del suelo, obra, Bomberos y certificados.", "CCB y RUT no sustituyen estos actos."]),
        (4.75, "02", "CUIDADORES Y AUXILIARES", ["No existe una licencia REPS individual de ‘cuidador social’ en el esquema analizado.", "Selección, formación, competencias observadas y SG-SST.", "Auxiliar de enfermería: título/ReTHUS, dirección y funciones explícitas.", "Director técnico: salud y/o ciencias sociales; se recomienda enfermera."]),
        (8.92, "03", "SERVICIOS DE SALUD", ["REPS cuando se prestan servicios de salud.", "Con IPS externa: verificar sede, servicio y modalidad.", "Administración de medicamentos, procedimientos y telemonitoreo no son funciones sociales automáticas.", "La alianza no habilita al centro."]),
    ]
    for x, num, ttl, its in cards:
        rect(s, x, 2.96, 3.82, 3.15, PAPER, LINE)
        pill(s, x + 0.23, 3.18, 0.58, num, MINT_2, GREEN, 9)
        text(s, x + 0.96, 3.23, 2.58, 0.23, ttl, 9.5, GREEN, True)
        bullets(s, x + 0.23, 3.74, 3.28, 2.08, its, 10.5, gap=7)
    rect(s, 0.58, 6.30, 12.16, 0.34, DARK)
    text(s, 0.80, 6.37, 11.72, 0.18, "CUIDADOR  ≠  AUXILIAR DE ENFERMERÍA  ≠  IPS", 10, MINT, True, align=PP_ALIGN.CENTER)
    source(s, "Fuentes: Leyes 1251 y 1315 [N02/N03] · Resolución 3100 [N22] · Ley 266 [N25] · informe 4 y 8.")


WEEKLY_HOURS, RELIEF = 42, 1.15


def carers_day(users):
    return ceil(ceil(users / 7) * (10 * 7 / WEEKLY_HOURS) * RELIEF)


def carers_residence(users):
    day = ceil(ceil(users / 7) * (16 * 7 / WEEKLY_HOURS) * RELIEF)
    night = ceil(max(2, ceil(users / 10)) * (8 * 7 / WEEKLY_HOURS) * RELIEF)
    return day, night, day + night


DAY_STAFF = {
    20: [1, 1, carers_day(20), 1, 1, 2, 2],
    35: [1, 1, carers_day(35), 1, 1, 3, 3],
    50: [1, 1, carers_day(50), 2, 2, 4, 4],
}
RES_STAFF = {
    20: [1, 1, carers_residence(20)[2], 1, 1, 2, 3],
    35: [1, 1, carers_residence(35)[2], 2, 2, 3, 4],
    50: [1, 2, carers_residence(50)[2], 2, 2, 4, 5],
}
assert [sum(DAY_STAFF[n]) for n in (20, 35, 50)] == [14, 20, 30]
assert [sum(RES_STAFF[n]) for n in (20, 35, 50)] == [23, 36, 49]


def slide_13(prs):
    s = base_slide(prs, 13, "Personas por fases")
    heading(s, "12 · Implementación", "El equipo se contrata por puertas, no por calendario",
            "Cifras base de planeación; el equipo externo de proyecto, salud, mantenimiento y transporte no está incluido.", size=26)
    phases = [
        ("FASE 0", "H01–H02", "3", "DISEÑO Y\nVIABILIDAD", "Dirección general · directora técnica · coordinación comercial/operativa.", "Sin anticipos ni compromiso irreversible."),
        ("FASE 1", "H03–H05", "5", "OBRA Y\nAUTORIZACIÓN", "Equipo anterior + operaciones/calidad + administración/familia.", "Sin admisión antes del acto correspondiente."),
        ("FASE 2", "H06–H09", "12", "PILOTO DIURNO\n12 USUARIOS", "4 cuidadores + dirección, calidad, social, administración, alimentos y limpieza.", "Competencias, red y tecnología simuladas."),
        ("FASE 3", "ESTABILIZAR", "14", "CENTRO DÍA\n20 CUPOS", "6 cuidadores + 8 personas en dirección y soporte.", "Recalcular antes de cada aumento de dependencia."),
        ("FASE 4", "OPCIONAL", "23", "RESIDENCIA\n20 CUPOS", "14 cuidadores/auxiliares + 9 personas en dirección y soporte.", "Noche y evacuación probadas; mínimo dos personas."),
    ]
    for i, (phase, code, total, ttl, body, gate) in enumerate(phases):
        x = 0.58 + i * 2.45
        rect(s, x, 2.06, 2.13, 4.12, PAPER if i != 2 else MINT_2, LINE)
        text(s, x + 0.17, 2.24, 1.15, 0.20, phase, 8.5, GREEN, True)
        text(s, x + 1.13, 2.24, 0.82, 0.20, code, 8, MUTED, True, align=PP_ALIGN.RIGHT)
        text(s, x + 0.17, 2.66, 1.18, 0.68, total, 38, GREEN, True, HEAD)
        text(s, x + 1.22, 3.04, 0.73, 0.20, "PERSONAS", 7.5, MUTED, True, align=PP_ALIGN.RIGHT)
        text(s, x + 0.17, 3.53, 1.78, 0.67, ttl, 13, INK, True, HEAD)
        text(s, x + 0.17, 4.35, 1.78, 0.88, body, 9.5, MUTED)
        rect(s, x + 0.13, 5.46, 1.87, 0.50, AMBER_2)
        text(s, x + 0.23, 5.54, 1.67, 0.32, gate, 7.8, "78551F", True)
    rect(s, 0.58, 6.34, 12.16, 0.30, DARK)
    text(s, 0.80, 6.40, 11.72, 0.18,
         "NO SON MÍNIMOS LEGALES UNIVERSALES  ·  Son equivalentes de tiempo completo redondeados para presupuestar y probar.",
         8.8, MINT, True, align=PP_ALIGN.CENTER)
    source(s, "Base: informe 3.1–3.3 y H01–H09. El cálculo debe validarse con tareas, dependencia, turnos, inmueble y simulación.")


def slide_14(prs):
    s = base_slide(prs, 14, "Escala")
    heading(s, "13 · Planta presupuestable", "Personas necesarias por escala y modalidad",
            "Escenario base de dependencia baja/media. Los cuidadores incluyen reserva de ausencias; la red externa se suma por contrato.", size=26)
    roles = ["Dirección técnica / enfermería", "Coordinación calidad / operaciones", "Cuidadores / auxiliares",
             "Activación / trabajo social", "Administración / familia", "Alimentación", "Limpieza / lavandería"]
    day_rows = [["CENTRO DÍA · PERSONAS", "20", "35", "50"]]
    res_rows = [["RESIDENCIA · PERSONAS", "20", "35", "50"]]
    for i, role in enumerate(roles):
        day_rows.append([role] + [str(DAY_STAFF[n][i]) for n in (20, 35, 50)])
        res_rows.append([role] + [str(RES_STAFF[n][i]) for n in (20, 35, 50)])
    day_rows.append(["TOTAL PERSONAS"] + [str(sum(DAY_STAFF[n])) for n in (20, 35, 50)])
    res_rows.append(["TOTAL PERSONAS"] + [str(sum(RES_STAFF[n])) for n in (20, 35, 50)])
    heights = [0.39] + [0.40] * 7 + [0.43]
    draw_table(s, 0.58, 2.02, [4.02, 0.62, 0.62, 0.62], heights, day_rows, 10.3)
    draw_table(s, 6.86, 2.02, [4.02, 0.62, 0.62, 0.62], heights, res_rows, 10.3)
    rect(s, 0.58, 5.92, 12.16, 0.76, AMBER_2)
    text(s, 0.77, 6.02, 11.78, 0.52,
         "SUPUESTOS  ·  Centro día: 10 h/d, 7 d; 1 puesto/7 usuarios. Residencia: 16 h diurnas (1:7) + 8 h nocturnas (1:10; mínimo 2).\n42 h/semana + 15 % ausencias; redondeo hacia arriba. Otras funciones son hipótesis de planta; alta dependencia y transferencias dobles exigen recalcular.",
         8.8, "78551F", spacing=0.95)
    source(s, "No es ratio oficial ni dotación aprobada por SDS. Validar jornada, pausas, SG-SST, suplencias, distribución física y evacuación.")


def slide_15(prs):
    s = base_slide(prs, 15, "Economía unitaria")
    heading(s, "14 · Sostenibilidad", "La ocupación no arregla una contribución negativa",
            "El precio se construye después de conocer planta, dependencia, costos variables y responsabilidad de terceros.")
    rect(s, 0.58, 2.04, 7.18, 2.15, DARK)
    text(s, 0.84, 2.29, 6.68, 0.22, "TRES FÓRMULAS PARA NO VENDER A CIEGAS", 10, AMBER, True)
    text(s, 0.84, 2.76, 6.62, 0.27, "INGRESO NETO  =  base + módulos propios + contratos", 13, MINT, True)
    text(s, 0.84, 3.20, 6.62, 0.27, "CONTRIBUCIÓN / USUARIO  =  ingreso neto − costo variable", 13, WHITE, True)
    text(s, 0.84, 3.64, 6.62, 0.27, "PUNTO DE EQUILIBRIO  =  fijos mensuales ÷ contribución", 13, WHITE, True)
    rect(s, 8.04, 2.04, 4.70, 4.36, PAPER, LINE)
    text(s, 8.30, 2.29, 4.15, 0.30, "ÁRBOL DE COSTOS", 12, GREEN, True)
    pill(s, 8.30, 2.83, 0.95, "FIJOS", MINT_2, GREEN, 8.5)
    bullets(s, 8.30, 3.26, 4.02, 1.20,
            ["Planta y suplencias.", "Inmueble, seguros y mantenimiento.", "Plataforma base y administración."], 10.8, gap=5)
    pill(s, 8.30, 4.60, 1.20, "VARIABLES", AMBER_2, "805719", 8.5)
    bullets(s, 8.30, 5.03, 4.02, 1.05,
            ["Alimentos, consumibles y lavandería.", "Terceros por uso y medios de pago.", "Apoyos adicionales por dependencia."], 10.8, gap=5)
    text(s, 0.58, 4.51, 7.10, 0.26, "CUATRO DATOS QUE FALTAN PARA DEFINIR TARIFAS", 10, GREEN, True)
    unknowns = [("01", "Predio y capacidad autorizada"), ("02", "Dependencia y minutos de tarea"),
                ("03", "Nómina, cotizaciones y red externa"), ("04", "Demanda, ocupación y permanencia")]
    for i, (num, label) in enumerate(unknowns):
        x, y = 0.58 + (i % 2) * 3.65, 4.94 + (i // 2) * 0.66
        rect(s, x, y, 3.45, 0.52, MINT_2 if i % 2 == 0 else PAPER, LINE)
        text(s, x + 0.14, y + 0.13, 0.35, 0.20, num, 8.5, GREEN, True)
        text(s, x + 0.56, y + 0.10, 2.72, 0.29, label, 10.2, INK, True)
    rect(s, 0.58, 6.34, 7.18, 0.30, AMBER_2)
    text(s, 0.77, 6.40, 6.82, 0.18, "Contratar la cobertura antes de vender el cupo; no después.", 9.3, "78551F", True, align=PP_ALIGN.CENTER)
    source(s, "Fuente: informe 7.7 y 9.4 · calculadora C01–C65. No se inventan tarifas, salarios ni precios de mercado.")


def slide_16(prs):
    s = base_slide(prs, 16, "Apertura")
    heading(s, "15 · Ruta H01–H09", "La autorización es una puerta; la operación segura es otra",
            "El calendario ordena el trabajo, pero nunca sustituye actos, competencias, contratos o simulaciones.")
    stages = [
        (0.58, "0–30 DÍAS", "H01–H02", "DECIDIR Y VALIDAR", ["Portafolio y exclusiones.", "Consulta escrita a SDS.", "Predio, uso y diagnóstico."], "No anticipos ni obra irreversible."),
        (3.70, "31–60 DÍAS", "H03–H05", "DISEÑAR Y AUTORIZAR", ["Obra, licencias y certificados.", "Contratos, datos y SG-SST.", "Expediente y cierre de hallazgos."], "No reservar como servicio autorizado."),
        (6.82, "61–90 DÍAS", "H06–H07", "ENTRENAR E INGRESAR", ["Planta, suplencias y simulacros.", "Red REPS/ReTHUS verificada.", "Ingreso controlado y auditoría."], "No conformidades críticas en cero."),
        (9.94, "CONTINUO", "H08–H09", "AUDITAR Y PILOTEAR", ["Mantener autorizaciones.", "Medir calidad y experiencia.", "Pilotar privacidad y tecnología."], "No escalar sin resultados verificados."),
    ]
    for i, (x, days, code, ttl, its, gate) in enumerate(stages):
        rect(s, x, 2.10, 2.80, 4.13, PAPER if i != 2 else MINT_2, LINE)
        text(s, x + 0.20, 2.32, 1.52, 0.23, days, 10, GREEN, True)
        pill(s, x + 1.80, 2.26, 0.76, code, AMBER_2, GREEN, 8)
        text(s, x + 0.20, 2.91, 2.38, 0.55, ttl, 15, INK, True, HEAD)
        bullets(s, x + 0.20, 3.64, 2.36, 1.38, its, 10.8, gap=7)
        rect(s, x + 0.16, 5.38, 2.48, 0.56, AMBER_2)
        text(s, x + 0.28, 5.48, 2.23, 0.34, gate, 8.7, "78551F", True)
        if i < 3:
            add_arrow(s, x + 2.82, 4.16, x + 3.06, GREEN)
    rect(s, 0.58, 6.40, 12.16, 0.25, DARK)
    text(s, 0.80, 6.43, 11.72, 0.17, "ABRIR = AUTORIZACIÓN + PLANTA + RED + SIMULACIÓN + EVIDENCIA", 9, MINT, True, align=PP_ALIGN.CENTER)
    source(s, "Fuente: informe 16.1–16.3 · ruta H01–H09 del explorador · controles P21–P24.")


def slide_17(prs):
    s = base_slide(prs, 17, "Tablero de control")
    heading(s, "16 · Gestión", "Medir seguridad, experiencia y economía en el mismo tablero",
            "Las metas se fijan después de una línea base; cero reportes no significa cero riesgos.")
    metrics = [
        ("K01", "Turnos con planta requerida", "Día/noche y dependencia, con suplencias."),
        ("K02", "Competencias observadas", "Transferencias, higiene, dignidad y alertas."),
        ("K08", "Participación y metas elegidas", "La voz de la persona, no solo asistencia."),
        ("K06", "Derivaciones cerradas", "Aceptación, atención, retorno y siguiente paso."),
        ("K15", "Concordancia registro–realidad", "Muestra, observación, errores y corrección."),
        ("K24", "Dignidad y comprensión", "Control percibido, alternativa y revocación."),
    ]
    for i, (code, ttl, detail) in enumerate(metrics):
        x, y = 0.58 + (i % 3) * 4.17, 2.04 + (i // 3) * 1.65
        rect(s, x, y, 3.82, 1.38, PAPER if i % 2 == 0 else MINT_2, LINE)
        pill(s, x + 0.20, y + 0.18, 0.64, code, AMBER_2, GREEN, 8)
        text(s, x + 1.01, y + 0.17, 2.52, 0.52, ttl, 13.5, INK, True, HEAD)
        text(s, x + 0.20, y + 0.85, 3.35, 0.30, detail, 9.8, MUTED)
    rect(s, 0.58, 5.48, 12.16, 0.62, DARK)
    text(s, 0.82, 5.62, 11.66, 0.31,
         "ECONOMÍA  ·  Ocupación segura  ·  contribución/usuario  ·  cartera  ·  permanencia y motivos de salida",
         10.5, MINT, True, align=PP_ALIGN.CENTER)
    rect(s, 0.58, 6.27, 12.16, 0.38, AMBER_2)
    text(s, 0.80, 6.35, 11.72, 0.20,
         "GO / NO-GO  ·  Autorización · cero brechas críticas · planta probada · red verificada · privacidad comprendida",
         9.3, "78551F", True, align=PP_ALIGN.CENTER)
    source(s, "Fuente: indicadores K01–K24 del informe. No premiar ocultamiento ni prometer ‘cero caídas’.")


def slide_18(prs):
    s = base_slide(prs, 18, "Decisión y fuentes", dark=True)
    heading(s, "17 · Próxima decisión", "Avanzar con centro día social; crecer solo con evidencia",
            "La operación comercial queda condicionada a autorización, predio viable, red contratada, equipo probado y piloto técnico.", dark=True, size=25)
    rect(s, 0.58, 1.98, 12.16, 0.64, MINT)
    text(s, 0.85, 2.14, 11.62, 0.28,
         "DECISIÓN PROPUESTA  ·  Validar 12 usuarios → estabilizar 20 → escalar o pernoctar",
         13.5, DARK, True, align=PP_ALIGN.CENTER)
    actions = [
        (0.58, "0–30", "CONGELAR", ["Producto, exclusiones y planta.", "Consultas escritas a SDS.", "Predio y presupuesto por cotizaciones."]),
        (4.75, "31–60", "CONSTRUIR", ["Diseño, contratos y permisos.", "Red IPS y verificación REPS/ReTHUS.", "Mapa de datos y perfiles de privacidad."]),
        (8.92, "61–90", "DEMOSTRAR", ["Competencias y simulacros.", "Autorización y cierre crítico.", "Piloto digital antes de escalar."]),
    ]
    for x, days, ttl, its in actions:
        rect(s, x, 2.90, 3.82, 1.60, DARK_2, "355148")
        text(s, x + 0.22, 3.10, 0.82, 0.30, days, 17, AMBER, True, HEAD)
        text(s, x + 1.20, 3.16, 2.27, 0.22, ttl, 10, MINT, True)
        bullets(s, x + 0.22, 3.58, 3.30, 0.73, its, 9.3, "C0D2C9", AMBER, gap=2)
    text(s, 0.58, 4.80, 4.0, 0.22, "FUENTES NUCLEARES UTILIZADAS", 9.5, AMBER, True)
    text(s, 0.58, 5.17, 5.85, 1.24,
         "N02 · Ley 1251 de 2008\nN03 · Ley 1315 de 2009\nN06 · Ley 1996 de 2019\nN22 · Resolución 3100 de 2019 y modificaciones\nN24 · Resolución 1644 de 2026",
         9.2, "C0D2C9", spacing=1.12)
    text(s, 6.76, 5.17, 5.85, 1.24,
         "N25 · Ley 266 de 1996\nN32 · Ley Estatutaria 1581 de 2012\nN35 · Decreto 1072 de 2015 — SG-SST\nN48 · Resolución 1403 de 2007\nPlanta · supuestos de planeación; no mínimos legales",
         9.2, "C0D2C9", spacing=1.12)
    link = text(s, 0.58, 6.57, 12.0, 0.22,
                "INFORME v1.2, ENLACES Y EXPLORADOR  ·  alarconmd.github.io/cuidado-personas-mayores-bogota/",
                9, MINT, True)
    link_run = link.text_frame.paragraphs[0].runs[0]
    link.click_action.hyperlink.address = "https://alarconmd.github.io/cuidado-personas-mayores-bogota/"
    link_run.font.color.rgb = C(MINT)
    link_run.font.underline = False


def build():
    generate_canvas()
    prs = Presentation()
    prs.slide_width = Inches(SW); prs.slide_height = Inches(SH)
    prs.core_properties.title = "Modelo de negocio · Cuidado de personas mayores en Bogotá"
    prs.core_properties.subject = "Business Model Canvas, planta por fases, habilitación e interdependencias"
    prs.core_properties.author = "Cuidado mayor, reglas claras"
    prs.core_properties.keywords = "Bogotá, cuidado, personas mayores, business model canvas, planta, habilitación"
    prs.core_properties.comments = "Cifras de planta: escenario de planeación; no mínimos legales ni cotización."
    for maker in [slide_01, slide_02, slide_03, slide_04, slide_05, slide_06,
                  slide_07, slide_08, slide_09, slide_10, slide_11, slide_12,
                  slide_13, slide_14, slide_15, slide_16, slide_17, slide_18]:
        maker(prs)
    assert len(prs.slides) == 18
    prs.save(PPTX_PATH)
    print(f"PPTX: {PPTX_PATH} ({PPTX_PATH.stat().st_size:,} bytes)")
    print(f"PNG:  {CANVAS_PATH} ({CANVAS_PATH.stat().st_size:,} bytes)")
    print("Planta centro día 20/35/50:", [sum(DAY_STAFF[n]) for n in (20, 35, 50)])
    print("Planta residencia 20/35/50:", [sum(RES_STAFF[n]) for n in (20, 35, 50)])


if __name__ == "__main__":
    build()
