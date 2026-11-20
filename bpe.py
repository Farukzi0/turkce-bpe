import re 
import json
from collections import Counter
ON_PARCALAMA_DESENI = re.compile(r" ?\S+|\s+(?!\S)|\s+")
def on_parcalama(metin):
    return ON_PARCALAMA_DESENI.findall(metin)
def kelime_sayilari(parcalar):
    sayac = Counter(parcalar) 
    sonuc = {}               

    for parca, sayi in sayac.items():
        sonuc[byte_parcala(parca)] = sayi
    return sonuc
def ikilileri_say(kelimeler):
    sayac = Counter()   # Boş bir sayaç

    for kelime, sayi in kelimeler.items():
        for i in range(len(kelime) - 1):                 # Kelimedeki her komşu ikili için
            ikili = (kelime[i], kelime[i+1])  # İkiliyi oluştur
            sayac[ikili] += sayi 

    return sayac
def kelimede_birlestir(kelime, ikili):
    yeni_token = ikili[0] + ikili[1]
    yeni = []
    i = 0
    while i < len(kelime):
        if i < len(kelime) - 1 and kelime[i] == ikili[0] and kelime[i+1] == ikili[1]:
            yeni.append(yeni_token)
            i += 2
        else:
            yeni.append(kelime[i])
            i += 1
    return tuple(yeni)
def birlestir(kelimeler, ikili):
    yeni_kelimeler = {}
    for kelime, sayi in kelimeler.items():
        yeni_kelimeler[kelimede_birlestir(kelime, ikili)] = sayi
    return yeni_kelimeler
   
#def train(metin, birlestirme_sayisi):
 #   kelimeler = kelime_sayilari(on_parcalama(metin))                      # 1. Parçala ve say (iki fonksiyonu iç içe kullan)
  #  birlestirmeler = []
#
 #   for _ in range(birlestirme_sayisi):
  #      ikililer = ikilileri_say(kelimeler)                   # 2. İkilileri say
#
 #       if not ikililer:                 # Birleştirecek ikili kalmadıysa
  #          break
#
 #       en_sik = max(ikililer, key=ikililer.get)   # 3. En sık ikiliyi bul
  #      kelimeler = birlestir(kelimeler, en_sik)                  # 4a. Birleştir
   #     birlestirmeler.append(en_sik)       # 4b. Kaydet
#
 #   return birlestirmeler
def train(metin, birlestirme_sayisi):
    kelimeler = kelime_sayilari(on_parcalama(metin))                      # 1. Parçala ve say (iki fonksiyonu iç içe kullan)
    birlestirmeler = []

    for _ in range(birlestirme_sayisi):
        ikililer = ikilileri_say(kelimeler)                   # 2. İkilileri say

        if not ikililer:                 # Birleştirecek ikili kalmadıysa
            break

        en_sik = max(ikililer, key=lambda ikili: (ikililer[ikili], ikili))
        kelimeler = birlestir(kelimeler, en_sik)                  # 4a. Birleştir
        birlestirmeler.append(en_sik)       # 4b. Kaydet

    return birlestirmeler
def decode(tokenler):
    return b"".join(tokenler).decode("utf-8")

def encode(metin, birlestirmeler):
    tokenler = []
    for parca in on_parcalama(metin):
        kelime = byte_parcala(parca)
        for ikili in birlestirmeler:
            kelime = kelimede_birlestir(kelime, ikili)
        tokenler.extend(kelime)
    return tokenler   

def byte_parcala(parca):
    return tuple(bytes([b]) for b in parca.encode("utf-8"))

def vocab_olustur(birlestirmeler):
    vocab = {i: bytes([i]) for i in range(256)}   # 0–255: tek byte'lar

    for sira, ikili in enumerate(birlestirmeler):
        vocab[256 + sira] = ikili[0] + ikili[1]                           # 256 ve sonrası: birleştirmeler

    return vocab

def numaralara_cevir(tokenler, ters_vocab):
    return [ters_vocab[token] for token in tokenler]


def tokenlere_cevir(numaralar, vocab):
    return [vocab[numara] for numara in numaralar]

class Tokenizer:
    def __init__(self):
        # Eğitilmemiş, boş bir tokenizer
        self.birlestirmeler = []
        self.vocab = vocab_olustur(self.birlestirmeler)
        self.ters_vocab = {token: numara for numara, token in self.vocab.items()}

    def egit(self, metin, birlestirme_sayisi):
        self.birlestirmeler = train(metin, birlestirme_sayisi)
        self.vocab = vocab_olustur(self.birlestirmeler)
        self.ters_vocab = {token: numara for numara, token in self.vocab.items()}

    def encode(self, metin):
        tokenler = encode(metin, self.birlestirmeler)
        return numaralara_cevir(tokenler, self.ters_vocab)

    def decode(self, numaralar):
        tokenler = tokenlere_cevir(numaralar, self.vocab)
        return decode(tokenler)
    def kaydet(self, dosya_yolu):
        ikili_numaralar = [
            [self.ters_vocab[sol], self.ters_vocab[sag]] for sol, sag in self.birlestirmeler
        ]
        with open(dosya_yolu, "w", encoding="utf-8") as f:
            json.dump(ikili_numaralar, f)
    def yukle(self, dosya_yolu):
        with open(dosya_yolu, encoding="utf-8") as f:
            ikili_numaralar = json.load(f)

        vocab = {i: bytes([i]) for i in range(256)}
        self.birlestirmeler = []

        for sol_no, sag_no in ikili_numaralar:
            sol = vocab[sol_no]
            sag = vocab[sag_no]
            self.birlestirmeler.append((sol, sag))
            vocab[len(vocab)] = sol + sag     # Yeni token'ı bir sonraki numaraya ekle

        self.vocab = vocab
        self.ters_vocab = {token: numara for numara, token in self.vocab.items()}