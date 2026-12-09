from pathlib import Path

from turkce_bpe import Tokenizer

KOK = Path(__file__).resolve().parent.parent

tok = Tokenizer()
tok.yukle(KOK / "modeller" / "tr_10k.json")


def goster(token):
    return token.decode("utf-8", errors="replace")

print("=== İlk 30 token ===")
for numara in range(256, 286):
    print(numara, repr(goster(tok.vocab[numara])))

print("\n=== En uzun 20 token ===")
en_uzunlar = sorted(tok.vocab.values(), key=len, reverse=True)[:20]
for token in en_uzunlar:
    print(repr(goster(token)))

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
