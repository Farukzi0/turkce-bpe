import time
import bpe

with open("wiki_tr.txt", encoding="utf-8") as f:
    metin = f.read()   # 2 milyon karakterin tamamı

baslangic = time.perf_counter()
tok = bpe.Tokenizer()
tok.birlestirmeler = bpe.train_hizli(metin, 5000)
print(f"5000 birleştirme: {time.perf_counter() - baslangic:.1f} saniye")