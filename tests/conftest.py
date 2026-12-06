"""Tests check the German texts (they were written against the German UI)."""
import os

os.environ.setdefault("FREESTREAM_LANG", "de")

# Tests never contact GitHub for updates
os.environ.setdefault("FREESTREAM_NO_UPDATE_CHECK", "1")
os.environ.setdefault("FREESTREAM_NO_SETUP", "1")  # Einrichtungsassistent nur in test_decksetup
os.environ.setdefault("FREESTREAM_SECRETS", "file")  # Schlüsselbund nur in test_vault (mit Attrappe)

import gc  # noqa: E402

import pytest  # noqa: E402

from freestream import theme  # noqa: E402

# Automatische Speicherbereinigung in der ganzen Testsuite aus: Hintergrund-Threads früherer Test-Fenster
# (FreeWave-Arbeits-Thread, Ducking, …) laufen weiter, und räumt die Bereinigung in einem davon Tk-Objekte
# auf, stürzt Tcl ab („Fatal Python error: Aborted“) oder meldet „main thread is not in main loop“.
# Aufgeräumt wird nach jedem Test im Haupt-Thread (unten).
theme.GC_AUTO_AFTER_CLOSE = False
gc.disable()


@pytest.fixture(autouse=True)
def _collect_tk_images():
    """Nach jedem Test im Haupt-Thread aufräumen (die automatische Bereinigung ist aus, siehe oben).

    Sonst räumt der Garbage Collector Tk-Bilder eines schon geschlossenen Fensters irgendwann
    in einem Hintergrund-Thread des nächsten Tests auf – der Tk-Aufruf aus dem falschen Thread
    blockiert dann diesen Thread (z. B. den Arbeits-Thread von FreeWave) für immer.
    """
    yield
    from freestream import system  # Ereignis-Threads von FreeWave (PulseWatch) nicht in den nächsten Test mitnehmen
    for w in list(system.PulseWatch.instances):
        w.stop()
    gc.collect()
    gc.disable()  # ein Test kann sie eingeschaltet haben – für die nächsten wieder aus (siehe oben)


@pytest.fixture(autouse=True)
def _forget_recent_loops():
    """Gemerkte Loopbacks (mixer._RECENT) gelten nur für den laufenden Test."""
    from freestream import mixer
    mixer._RECENT["at"] = 0.0
    mixer._WRITTEN.clear()
    mixer.WATCH = False  # kein pactl subscribe im Hintergrund (eigener Test in test_deckgui)
    from freestream import native
    native.DeckMeters.ENABLED = False  # keine parec-Messung im Hintergrund (eigene Tests in test_meters)
    yield
    mixer._RECENT["at"] = 0.0
    mixer._WRITTEN.clear()
