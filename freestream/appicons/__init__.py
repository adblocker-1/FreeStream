"""App-Symbole von FreeDeck und FreeWave (eigene Grafiken, mit ElevenLabs erzeugt): SVG für das Menü der
Desktop-Umgebung, daraus vorgerendertes PNG für Fenster, Systembereich und Seitenleiste – so braucht das
Programm zur Laufzeit keine SVG-Bibliothek."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {"deck": "freedeck", "wave": "freewave"}


def load(kind, size):
    """Symbol als RGBA-Bild in size × size ("deck" = FreeDeck, "wave" = FreeWave); None, wenn es fehlt."""
    from PIL import Image
    try:
        im = Image.open(HERE / f"{FILES[kind]}.png").convert("RGBA")
    except (KeyError, OSError):
        return None
    return im if im.size == (size, size) else im.resize((size, size), Image.LANCZOS)
