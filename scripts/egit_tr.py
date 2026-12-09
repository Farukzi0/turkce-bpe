import time
from pathlib import Path

from turkce_bpe import Tokenizer

KOK = Path(__file__).resolve().parent.parent
VERI = KOK / "data" / "wiki_tr.txt"
TEST = KOK / "data" / "wiki_tr_test.txt"
MODEL = KOK / "modeller" / "tr_10k.json"

with open(VERI, encoding="utf-8") as f:
    metin = f.read()

bolme = int(len(metin) * 0.9)
egitim, test = metin[:bolme], metin[bolme:]

with open(TEST, "w", encoding="utf-8") as f:
    f.write(test)

tok = Tokenizer()
baslangic = time.perf_counter()
tok.egit(egitim, 10_000)
print(f"Eğitim süresi: {time.perf_counter() - baslangic:.1f} saniye")

MODEL.parent.mkdir(exist_ok=True)
tok.kaydet(MODEL)
print(f"Kaydedildi: {MODEL.relative_to(KOK)}")
