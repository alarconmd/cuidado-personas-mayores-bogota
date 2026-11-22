"""Descarga y extrae evidencia arquitectónica con referencia de página."""
from pathlib import Path
import io, json, re
import requests
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "fuentes"
OUT.mkdir(exist_ok=True)
URLS = {
    "ntc_4140": "https://curaduria1soacha.com/wp-content/uploads/2022/08/cu1soa-ntc-4140-pasillo-corrd.pdf",
    "ntc_4143": "https://curaduria1soacha.com/wp-content/uploads/2022/08/cu1soa-ntc-4143-ed-rampas-fijas.pdf",
    "ntc_4201": "https://curaduria1soacha.com/wp-content/uploads/2022/08/cu1soa-ntc-4201.pdf",
    "ntc_4145": "https://curaduria1soacha.com/wp-content/uploads/2022/08/cu1soa-ntc-4145-escaleras.pdf",
    "sdis_comunidad": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260820_mnl_pss_048_v0_manual_servicio_comunidad_cuidado.pdf",
    "sdis_transitorio": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260320_mnl_pss_040_v0_servicio_cuidado_transitorio_dia_noche_.pdf",
    "sdis_casa_sabiduria": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260430_mnl_pss_042_v0_manual_servicio_casa_sabiduria.pdf",
}
PATTERN = re.compile(r"(?:media caña|bot[oó]n|timbre|dormitorio|pasillo|corredor|rampa|pasamano|agarradera|puerta|ascensor|escalera|baño|ducha|inodoro|lavamanos|comedor|camilla|pendiente|ancho|altura|\d[\d.,]*\s*(?:m2|m²|m|cm|mm|%))", re.I)


def main():
    index = []
    for ident, url in URLS.items():
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=90)
        response.raise_for_status()
        reader = PdfReader(io.BytesIO(response.content))
        pages = []
        for number, page in enumerate(reader.pages, 1):
            text = page.extract_text() or ""
            pages.append(f"\n===== PÁGINA {number} =====\n{text}")
            matches = [line.strip() for line in text.splitlines() if PATTERN.search(line)]
            if matches:
                index.append({"fuente": ident, "pagina": number, "lineas": matches})
        (OUT / f"{ident}.txt").write_text("\n".join(pages), encoding="utf-8")
        print(f"{ident}: {len(reader.pages)} páginas; {len(response.content):,} bytes")
    (ROOT / "research" / "dimensiones_indice.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Líneas indexadas: {len(index)}")


if __name__ == "__main__":
    main()
