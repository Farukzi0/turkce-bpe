import bpe

tok = bpe.Tokenizer()
tok.yukle("tr_10k.json")

def goster(token):
    return token.decode("utf-8", errors="replace")

# 1. İlk 30 birleştirme
print("=== İlk 30 token ===")
for numara in range(256, 286):
    print(numara, repr(goster(tok.vocab[numara])))

# 2. En uzun 20 token
print("\n=== En uzun 20 token ===")
en_uzunlar = sorted(tok.vocab.values(), key=len, reverse=True)[:20]
for token in en_uzunlar:
    print(repr(goster(token)))

# 3. Örnek cümleler nasıl bölünüyor?
print("\n=== Örnek bölmeler ===")
cumleler = [
    "Evlerimizden çıkamadığımız günleri unutmayacağız.",
    "Çekoslovakyalılaştıramadıklarımızdanmışsınız.",
    "İşletim sistemi, donanımı yöneten bir programdır.",
    "Yapay zekâ modelleri Türkçe metinleri nasıl parçalara ayırıyor?",
]
for cumle in cumleler:
    numaralar = tok.encode(cumle)
    parcalar = [goster(tok.vocab[n]) for n in numaralar]
    print(f"\n{cumle}")
    print(f"  {len(numaralar)} token: {' | '.join(parcalar)}")