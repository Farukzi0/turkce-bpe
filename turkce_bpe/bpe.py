import heapq
import json
from collections import Counter, defaultdict

import regex

ON_PARCALAMA_DESENI = regex.compile(r"'\p{L}+| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+")


def on_parcalama(metin):
    return ON_PARCALAMA_DESENI.findall(metin)


def byte_parcala(parca):
    return tuple(bytes([b]) for b in parca.encode("utf-8"))


def kelime_sayilari(parcalar):
    sayac = Counter(parcalar)
    sonuc = {}
    for parca, sayi in sayac.items():
        sonuc[byte_parcala(parca)] = sayi
    return sonuc


def ikilileri_say(kelimeler):
    sayac = Counter()
    for kelime, sayi in kelimeler.items():
        for i in range(len(kelime) - 1):
            ikili = (kelime[i], kelime[i + 1])
            sayac[ikili] += sayi
    return sayac


def kelimede_birlestir(kelime, ikili):
    yeni_token = ikili[0] + ikili[1]
    yeni = []
    i = 0
    while i < len(kelime):
        if i < len(kelime) - 1 and kelime[i] == ikili[0] and kelime[i + 1] == ikili[1]:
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


def train(metin, birlestirme_sayisi):
    kelimeler = kelime_sayilari(on_parcalama(metin))
    birlestirmeler = []

    for _ in range(birlestirme_sayisi):
        ikililer = ikilileri_say(kelimeler)
        if not ikililer:
            break

        en_sik = min(ikililer, key=lambda ikili: (-ikililer[ikili], ikili))
        kelimeler = birlestir(kelimeler, en_sik)
        birlestirmeler.append(en_sik)

    return birlestirmeler


def train_hizli(metin, birlestirme_sayisi):
    kelime_sozlugu = kelime_sayilari(on_parcalama(metin))
    kelimeler = list(kelime_sozlugu.keys())
    sayilar = list(kelime_sozlugu.values())

    ikili_sayilari = Counter()
    dizin = defaultdict(set)

    for idx, kelime in enumerate(kelimeler):
        for ikili in zip(kelime, kelime[1:]):
            ikili_sayilari[ikili] += sayilar[idx]
            dizin[ikili].add(idx)

    heap = [(-sayi, ikili) for ikili, sayi in ikili_sayilari.items()]
    heapq.heapify(heap)

    birlestirmeler = []
    for _ in range(birlestirme_sayisi):
        en_sik = None
        while heap:
            negatif_sayi, ikili = heapq.heappop(heap)
            if ikili_sayilari.get(ikili, 0) == -negatif_sayi:
                en_sik = ikili
                break
        if en_sik is None:
            break
        birlestirmeler.append(en_sik)

        degisenler = set()

        for idx in list(dizin[en_sik]):
            eski = kelimeler[idx]
            sayi = sayilar[idx]

            for ikili in zip(eski, eski[1:]):
                ikili_sayilari[ikili] -= sayi
                if ikili_sayilari[ikili] == 0:
                    del ikili_sayilari[ikili]
                dizin[ikili].discard(idx)
                degisenler.add(ikili)

            yeni = kelimede_birlestir(eski, en_sik)
            kelimeler[idx] = yeni

            for ikili in zip(yeni, yeni[1:]):
                ikili_sayilari[ikili] += sayi
                dizin[ikili].add(idx)
                degisenler.add(ikili)

        for ikili in degisenler:
            if ikili in ikili_sayilari:
                heapq.heappush(heap, (-ikili_sayilari[ikili], ikili))

    return birlestirmeler


def encode(metin, birlestirmeler):
    tokenler = []
    for parca in on_parcalama(metin):
        kelime = byte_parcala(parca)
        for ikili in birlestirmeler:
            kelime = kelimede_birlestir(kelime, ikili)
        tokenler.extend(kelime)
    return tokenler


def decode(tokenler):
    return b"".join(tokenler).decode("utf-8")


def vocab_olustur(birlestirmeler):
    vocab = {i: bytes([i]) for i in range(256)}
    for sira, ikili in enumerate(birlestirmeler):
        vocab[256 + sira] = ikili[0] + ikili[1]
    return vocab


def numaralara_cevir(tokenler, ters_vocab):
    return [ters_vocab[token] for token in tokenler]


def tokenlere_cevir(numaralar, vocab):
    return [vocab[numara] for numara in numaralar]


class Tokenizer:
    def __init__(self):
        # Hiç birleştirmesi olmayan boş bir tokenizer kurar:
        # sözlükte sadece 256 tek byte ve en sondaki <|son|> tokeni bulunur.
        self.birlestirmeler = []
        self.vocab = vocab_olustur(self.birlestirmeler)
        self._rehberi_tamamla()

    def egit(self, metin, birlestirme_sayisi):
        # Metin üzerinde en fazla `birlestirme_sayisi` kadar BPE birleştirmesi öğrenir
        # (hızlı, heap tabanlı sürümle) ve sözlüğü bu birleştirmelere göre yeniden kurar.
        self.birlestirmeler = train_hizli(metin, birlestirme_sayisi)
        self.vocab = vocab_olustur(self.birlestirmeler)
        self._rehberi_tamamla()

    def encode(self, metin):
        tokenler = []
        for parca in on_parcalama(metin):                 # (1) Metni ön parçalara ayır
            tokenler.extend(self._parcayi_kodla(parca))   # (2) Dönen token'ları listeye ekle
        return numaralara_cevir(tokenler, self.ters_vocab)

    def decode(self, numaralar):
        # Token numaralarını byte'lara, byte'ları da tekrar UTF-8 metne çevirir.
        tokenler = tokenlere_cevir(numaralar, self.vocab)
        return decode(tokenler)

    def encode_belgeler(self, belgeler):
        # Birden fazla belgeyi tek bir numara dizisine çevirir; her belgenin
        # sonuna <|son|> tokeni ekler ki model belgelerin nerede bittiğini bilsin.
        numaralar = []
        for belge in belgeler:
            tokenler = self.encode(belge)
            tokenler.append(self.son_id)
            numaralar.extend(tokenler)
        return numaralar

    def kaydet(self, dosya_yolu):
        # Birleştirmeleri JSON dosyasına yazar. Her birleştirme, birleşen iki
        # tokenin numarası olarak saklanır: [[sol_no, sag_no], ...]
        ikili_numaralar = [
            [self.ters_vocab[sol], self.ters_vocab[sag]] for sol, sag in self.birlestirmeler
        ]
        with open(dosya_yolu, "w", encoding="utf-8") as f:
            json.dump(ikili_numaralar, f)

    def yukle(self, dosya_yolu):
        # kaydet() ile yazılmış dosyayı okur; birleştirmeleri sırayla uygulayarak
        # sözlüğü baştan kurar (her yeni token bir sonraki boş numarayı alır).
        with open(dosya_yolu, encoding="utf-8") as f:
            ikili_numaralar = json.load(f)

        vocab = {i: bytes([i]) for i in range(256)}
        self.birlestirmeler = []

        for sol_no, sag_no in ikili_numaralar:
            sol = vocab[sol_no]
            sag = vocab[sag_no]
            self.birlestirmeler.append((sol, sag))
            vocab[len(vocab)] = sol + sag

        self.vocab = vocab
        self._rehberi_tamamla()

    def _rehberi_tamamla(self):
        # Sözlüğün sonuna özel <|son|> tokenini ekler ve encode için gereken
        # ters sözlüğü (token byte'ları -> numara) oluşturur.
        self.onbellek = {}
        self.sira = {ikili: sira for sira, ikili in enumerate(self.birlestirmeler)}
        self.son_id = len(self.vocab)
        self.vocab[self.son_id] = b"<|son|>"
        self.ters_vocab = {token: numara for numara, token in self.vocab.items()}

    def _parcayi_kodla(self, parca):
        if parca in self.onbellek:                  
            return self.onbellek[parca]             

        kelime = byte_parcala(parca)
        while True:
            # Kelimedeki, tabloda olan ikilileri bul
            adaylar = [ikili for ikili in zip(kelime, kelime[1:]) if ikili in self.sira]

            # Tabloda olan ikili kalmadıysa dur
            if not adaylar:
                break

            # En erken öğrenileni seç
            en_erken = min(adaylar, key=lambda ikili: self.sira[ikili])

            # Birleştir
            kelime = kelimede_birlestir(kelime, en_erken)

        self.onbellek[parca] = kelime               
        return kelime