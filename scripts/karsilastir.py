import time
from pathlib import Path

import tiktoken

from turkce_bpe import Tokenizer

KOK = Path(__file__).resolve().parent.parent
metin = (KOK / "data" / "wiki_tr_test.txt").read_text(encoding="utf-8")
kelime_sayisi = len(metin.split())
byte_sayisi = len(metin.encode("utf-8"))

benim = Tokenizer()
benim.yukle(KOK / "modeller" / "tr_10k.json")

tokenizerlar = [("turkce_bpe (10k)", len(benim.vocab), benim.encode)]
for ad, kodlama in [("GPT-4 (cl100k)", "cl100k_base"), ("GPT-4o (o200k)", "o200k_base")]:
    enc = tiktoken.get_encoding(kodlama)
    enc.encode("ısınma")
    tokenizerlar.append((ad, enc.n_vocab, enc.encode))

print(f"Metin: {len(metin):,} karakter, {kelime_sayisi:,} kelime\n")
print(f"| Tokenizer | Sözlük | Token | Token/kelime | Byte/token | Süre |")
print(f"|---|---|---|---|---|---|")
for ad, sozluk, encode in tokenizerlar:
    baslangic = time.perf_counter()
    numaralar = encode(metin)
    sure = time.perf_counter() - baslangic
    print(f"| {ad} | {sozluk:,} | {len(numaralar):,} | {len(numaralar) / kelime_sayisi:.2f} "
          f"| {byte_sayisi / len(numaralar):.2f} | {sure:.2f} sn |")

ornek = "İstanbul'da yaşayan öğrenciler sınavlara hazırlanıyor."
print(f"\n{ornek}")
print("turkce_bpe:", " | ".join(benim.decode([n]) for n in benim.encode(ornek)))
for ad, kodlama in [("GPT-4", "cl100k_base"), ("GPT-4o", "o200k_base")]:
    enc = tiktoken.get_encoding(kodlama)
    parcalar = [enc.decode_single_token_bytes(n).decode("utf-8", "replace") for n in enc.encode(ornek)]
    print(f"{ad}:", " | ".join(parcalar))
