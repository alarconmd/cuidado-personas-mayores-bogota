from pathlib import Path
from zipfile import ZipFile
import hashlib

from PIL import Image, ImageStat
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[1]
PPTX = ROOT / "Presentacion_Modelo_Negocio_Cuidado_Mayor_Bogota.pptx"
PNG = ROOT / "Business_Model_Canvas_Cuidado_Mayor_Bogota.png"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert PPTX.exists() and PPTX.stat().st_size > 100_000
    assert PNG.exists() and PNG.stat().st_size > 100_000
    with ZipFile(PPTX) as package:
        assert package.testzip() is None
        media_hashes = [hashlib.sha256(package.read(name)).hexdigest()
                        for name in package.namelist() if name.startswith("ppt/media/")]
        assert sha256(PNG) in media_hashes, "El canvas insertado no coincide con el PNG entregable"

    prs = Presentation(PPTX)
    assert len(prs.slides) == 18
    assert round(prs.slide_width / prs.slide_height, 3) == 1.778
    required = {
        1: ["Cuidado que se puede", "Privacidad"],
        2: ["Un núcleo social", "Centro día social", "Residencia supervisada"],
        5: [],
        8: ["Higiene y transferencias", "Medicamentos", "Familia y privacidad"],
        12: ["SÍ.", "CUIDADORES Y AUXILIARES", "ReTHUS"],
        13: ["12", "14", "23", "NO SON MÍNIMOS LEGALES UNIVERSALES"],
        14: ["14", "20", "30", "36", "49", "42 h/semana", "15 % ausencias"],
        18: ["Avanzar con centro día social", "N22", "alarconmd.github.io"],
    }
    all_text = []
    for index, slide in enumerate(prs.slides, 1):
        texts = [shape.text for shape in slide.shapes
                 if getattr(shape, "has_text_frame", False) and shape.text.strip()]
        joined = "\n".join(texts)
        all_text.append(joined)
        for needle in required.get(index, []):
            assert needle in joined, f"Diapositiva {index}: falta {needle!r}"
        for shape in slide.shapes:
            assert shape.left >= -1000 and shape.top >= -1000, f"Forma fuera de origen en {index}"
            assert shape.left + shape.width <= prs.slide_width + 2000, f"Forma fuera de ancho en {index}"
            assert shape.top + shape.height <= prs.slide_height + 2000, f"Forma fuera de alto en {index}"
    deck_text = "\n".join(all_text)
    assert "TODO" not in deck_text and "Lorem ipsum" not in deck_text
    assert "CUIDADOR  ≠  AUXILIAR DE ENFERMERÍA  ≠  IPS" in deck_text
    portal = "https://alarconmd.github.io/cuidado-personas-mayores-bogota/"
    links = [shape.click_action.hyperlink.address for shape in prs.slides[17].shapes]
    assert portal in links, "Falta el enlace clicable al portal en la diapositiva 18"

    image = Image.open(PNG)
    image.verify()
    image = Image.open(PNG).convert("RGB")
    assert image.size == (3840, 2160)
    assert ImageStat.Stat(image.convert("L")).stddev[0] > 20
    assert len(image.getcolors(maxcolors=1_000_000) or []) > 20

    print("VALIDACIÓN PRESENTACIÓN: OK")
    print("18 diapositivas · 16:9 · paquete PPTX íntegro · formas dentro del lienzo")
    print("Canvas 3840×2160 · PNG íntegro · misma imagen incorporada en diapositiva 5")
    print("PPTX SHA-256:", sha256(PPTX))
    print("PNG  SHA-256:", sha256(PNG))


if __name__ == "__main__":
    main()
