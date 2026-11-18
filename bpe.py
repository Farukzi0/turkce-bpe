import re 
from collections import Counter
ON_PARCALAMA_DESENI = re.compile(r" ?\S+|\s+(?!\S)|\s+")
def on_parcalama(metin):
    return ON_PARCALAMA_DESENI.findall(metin)
def kelime_sayilari(parcalar):
    sayac = Counter(parcalar) 
    sonuc = {}               

    for parca, sayi in sayac.items():
        sonuc[tuple(parca)] = sayi
    return sonuc
def ikilileri_say(kelimeler):
    sayac = Counter()   # Boş bir sayaç

    for kelime, sayi in kelimeler.items():
        for i in range(len(kelime) - 1):                 # Kelimedeki her komşu ikili için
            ikili = (kelime[i], kelime[i+1])  # İkiliyi oluştur
            sayac[ikili] += sayi 

    return sayac
def birlestir(kelimeler, ikili):
    yeni_token = ikili[0] + ikili[1]   # ("e", "v") → "ev"
    yeni_kelimeler = {}

    for kelime, sayi in kelimeler.items():
        yeni = []
        i = 0
        while i < len(kelime):
            # Burada ve bir sonraki konumda aranan ikili mi var?
            if i < len(kelime) - 1 and (kelime[i], kelime[i + 1]) == ikili:
                yeni.append(yeni_token)
                i += 2
            else:
                yeni.append(kelime[i])
                i += 1
        yeni_kelimeler[tuple(yeni)] = sayi

    return yeni_kelimeler    