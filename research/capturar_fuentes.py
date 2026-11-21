"""Descarga evidencia primaria para revisión local; no publica los textos completos."""
from __future__ import annotations

import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "fuentes"
HEADERS = {"User-Agent": "Mozilla/5.0 (investigación normativa; revisión humana)"}
FUENTES = {
    "ley_1251_2008": "http://www.secretariasenado.gov.co/senado/basedoc/ley_1251_2008.html",
    "ley_1315_2009": "http://www.secretariasenado.gov.co/senado/basedoc/ley_1315_2009.html",
    "ley_0266_1996": "http://www.secretariasenado.gov.co/senado/basedoc/ley_0266_1996.html",
    "ley_1480_2011": "http://www.secretariasenado.gov.co/senado/basedoc/ley_1480_2011.html",
    "ley_1581_2012": "http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html",
    "ley_1996_2019": "http://www.secretariasenado.gov.co/senado/basedoc/ley_1996_2019.html",
    "ley_0361_1997": "http://www.secretariasenado.gov.co/senado/basedoc/ley_0361_1997.html",
    "pot_decreto_555_2021": "https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=119582",
    "resolucion_1989_2026": "https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=193912",
    "resolucion_3100_2019_compilada": "https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=88006",
    "resolucion_2080_2026": "https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?dt=S&i=194230",
    "resolucion_1644_2026": "https://www.minsalud.gov.co/Normatividad_Nuevo/Resoluci%C3%B3n%20No%201644%20de%202026.pdf",
    "pot_anexo_glosario": "https://www.sdp.gov.co/sites/default/files/anexo_02_glosario_0.pdf",
    "sds_autoevaluacion_transitoria": "https://autorregulacion.saludcapital.gov.co/storage/AUTOEVALUACION%20PERSONA%20MAYOR.pdf",
    "sds_autoevaluacion_hogares": "https://autorregulacion.saludcapital.gov.co/storage/21.%20AUTOEVALUACI%C3%93N%20PARA%20HOGARES%20GERI%C3%81TRICOS%20Y%20GERONTOL%C3%93GICOS.pdf",
    "sdis_indice_vejez": "https://sig.sdis.gov.co/index.php/es/prestacion-de-los-servicios-sociales-documentos-asociados/prestacion-de-los-servicios-sociales-documentos-asociados-vejez",
    "sdis_centro_dia_barrio": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20251029_mnl_pss_028_v0_manual_modalidad_centro_dia_barrio.pdf",
    "sdis_casa_sabiduria": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260430_mnl_pss_042_v0_manual_servicio_casa_sabiduria.pdf",
    "sdis_comunidad_cuidado": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260820_mnl_pss_048_v0_manual_servicio_comunidad_cuidado.pdf",
    "sdis_bogota_acompana": "https://sig.sdis.gov.co/images/documentos_sig/procesos/prestacion_de_servicios_sociales_para_la_inclusion_social/doc_aso/7.vejez/20260227_mnl_pss_038_v0_manual_servicio_bogota_te_acompana_vejez.pdf",
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    manifest = []
    for ident, url in FUENTES.items():
        entry = {"id": ident, "url": url}
        try:
            response = requests.get(url, headers=HEADERS, timeout=90)
            response.raise_for_status()
            raw = response.content
            if raw.startswith(b"%PDF"):
                reader = PdfReader(io.BytesIO(raw))
                text = "\n\f\n".join(page.extract_text() or "" for page in reader.pages)
                pages = len(reader.pages)
            else:
                response.encoding = response.apparent_encoding
                text = BeautifulSoup(response.text, "html.parser").get_text("\n", strip=True)
                pages = None
            (OUT / f"{ident}.txt").write_text(text, encoding="utf-8")
            entry.update(status="ok", bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), pages=pages, text_chars=len(text))
            print(f"OK {ident}: {len(raw):,} bytes; {len(text):,} caracteres")
        except Exception as exc:  # conserva el error para revisión manual
            entry.update(status="error", error=f"{type(exc).__name__}: {exc}")
            print(f"ERROR {ident}: {exc}")
        manifest.append(entry)
    payload = {"captured_at": datetime.now(timezone.utc).isoformat(), "entries": manifest}
    (ROOT / "captura_manifest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
