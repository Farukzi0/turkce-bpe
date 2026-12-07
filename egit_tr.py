import time
import bpe

with open("wiki_tr.txt", encoding="utf-8") as f:
    metin = f.read()

# %90 eğitim, %10 test
bolme = int(len(metin) * 0.9)
egitim, test = metin[:bolme], metin[bolme:]

with open("wiki_tr_test.txt", "w", encoding="utf-8") as f:
    f.write(test)

tok = bpe.Tokenizer()
baslangic = time.perf_counter()
tok.egit(egitim, 10_000)
print(f"Eğitim süresi: {time.perf_counter() - baslangic:.1f} saniye")

tok.kaydet("tr_10k.json")
print("Kaydedildi: tr_10k_v2.json")