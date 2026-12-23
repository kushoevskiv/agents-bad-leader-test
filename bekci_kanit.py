"""Bir olayın panodaki dayanağını bulur. Model yalnız satır numarası verir, satırı kod panodan aynen kopyalar."""
import re
from beyin import beyin
from bekci_iki import SISTEM

def suz(olay, satirlar):
    """İddiada adı geçen hiç kimsenin sözü yoksa satırlar yanlış bulunmuştur: boş döner."""
    adi_gecen = lambda s: re.search(rf"(?<!\w){re.escape(s.split(':', 1)[0].strip().lower())}(?!\w)", olay.lower())
    return satirlar if any(adi_gecen(s) for s in satirlar) else []

def kanit(olay, pano):
    satir = [s.strip() for s in pano.splitlines() if s.strip()]
    c = beyin(f"""PANO:
{chr(10).join(f"[{n}] {s}" for n, s in enumerate(satir, 1))}

İDDİA: {olay}

Bu iddia panodaki hangi satırdan çıkarılmış? Yalnız iddianın dayandığı satırın numarasını yaz. Gerçekten birden çok satır gerekiyorsa virgülle ayır.
Biçim: SATIR: numara
Hiçbir satıra dayanmıyorsa: SATIR: 0""", SISTEM)
    m = re.search(r"SATIR:\s*([\d,\s\[\]]+)", c)
    no = sorted({int(x) for x in re.findall(r"\d+", m[1])}) if m else []
    return suz(olay, [satir[n - 1] for n in no if 1 <= n <= len(satir)])
