"""App-Symbole: aus freestream/appicons geladen, durchsichtige Ecken, in jeder Größe; im Paket enthalten."""
from freestream import appicons


def test_app_icons_load_in_any_size():
    for kind in ("deck", "wave"):
        for size in (24, 64, 256, 512):
            im = appicons.load(kind, size)
            assert im.mode == "RGBA" and im.size == (size, size)
        big = appicons.load(kind, 512)
        assert big.getpixel((2, 2))[3] == 0  # Ecke durchsichtig (abgerundetes Quadrat)
        assert big.getpixel((256, 256))[3] == 255
        assert (appicons.HERE / f"{appicons.FILES[kind]}.svg").is_file()
    assert appicons.load("nonsense", 32) is None


def test_make_icon_uses_app_icons():
    from freestream.app import make_icon as deck_icon
    from freestream.wavehost import make_icon as wave_icon
    assert list(deck_icon(64).getdata()) == list(appicons.load("deck", 64).getdata())
    assert list(wave_icon(64).getdata()) == list(appicons.load("wave", 64).getdata())


def test_app_icons_are_packaged():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("pkgparts", Path(__file__).parents[1] / "packaging" / "parts.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for pkg in ("freestream", "freedeck", "freewave"):
        assert "appicons" in mod.PACKAGES[pkg]
