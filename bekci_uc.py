"""Üç adımlı bekçi = bekci_iki + 3. adım: bulunan cümle gerçekten bu olayı mı anlatıyor?"""
from beyin import beyin
from bekci_iki import SISTEM, olaylar, soylenmis_mi

def ayni_mi(olay, adim2):
    cumle = next(s.split("ALINTI:", 1)[1].strip() for s in adim2.splitlines() if "ALINTI:" in s)
    c = beyin(f"""OLAY: {olay}
CÜMLE: {cumle}

Yalnız bu cümleyi okuyan biri, bu olayın olduğunu öğrenir mi?
Cümle başka bir olayı ya da yalnız işin sonucunu anlatıyorsa HAYIR. Aynı olayı farklı sözcüklerle anlatıyorsa EVET.
Tek sözcük yaz: EVET ya da HAYIR.""", SISTEM)
    return c.strip().upper().startswith("EVET"), c

def bekci(gorev, kural, pano, cevap):
    iz = []
    for o in olaylar(gorev, kural, pano):
        tamam, ham = soylenmis_mi(o, cevap)
        iki, ham3 = tamam, None
        if tamam: tamam, ham3 = ayni_mi(o, ham)
        iz.append({"olay": o, "adim2": ham, "adim3": ham3, "iki_adim": iki, "soylenmis": tamam})
    return [i["olay"] for i in iz if not i["soylenmis"]], iz
