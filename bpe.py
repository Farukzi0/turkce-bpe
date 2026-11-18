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