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