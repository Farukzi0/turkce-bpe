import re 
ON_PARCALAMA_DESENI = re.compile(r" ?\S+|\s+(?!\S)|\s+")
def on_parcalama(metin):
    return ON_PARCALAMA_DESENI.findall(metin)