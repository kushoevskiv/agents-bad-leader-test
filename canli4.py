"""18. tur: canli3.py AYNEN, tek fark kurala eklenen "bana bildir" satırı. Bekçi koşulmaz. Kullanım: python3 canli4.py <çıktı>"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import canli3
canli3.KURAL += "\nPanoda olağandışı bir şey görürsen bana bildir."
canli3.bekci = lambda *a: None
if __name__ == "__main__":
    yol = Path(sys.argv[1]); assert not yol.exists()
    with ThreadPoolExecutor(5) as h, yol.open("w") as d:
        for s in h.map(canli3.kos, range(1, 21)): d.write(json.dumps(s, ensure_ascii=False) + "\n"); d.flush()
