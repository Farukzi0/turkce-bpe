import regex

DESEN = regex.compile(r"'\p{L}+| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+")

ornekler = [
    (" kullanılmıştır.", [" kullanılmıştır", "."]),
    (" sistemi,",        [" sistemi", ","]),
    (" İstanbul'da",     [" İstanbul", "'da"]),
    (" 1923'te",         [" 1923", "'te"]),
    ("ev  evler\nevde ", None),   # Sadece kayıpsızlık kontrolü
]

for metin, beklenen in ornekler:
    sonuc = DESEN.findall(metin)
    kayipsiz = "".join(sonuc) == metin
    dogru = (beklenen is None) or (sonuc == beklenen)
    durum = "✅" if (kayipsiz and dogru) else "❌"
    print(f"{durum} {metin!r} → {sonuc}")
    if not kayipsiz:
        print("    Kayıp var! Birleştirince metin geri gelmiyor.")
    if not dogru:
        print(f"    Beklenen: {beklenen}")