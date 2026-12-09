from bpe import (
    on_parcalama,
    kelime_sayilari,
    ikilileri_say,
    birlestir,
    train,
    encode,
    decode,
    Tokenizer,
    train_hizli,
)
def test_basit_cumle_kayipsiz():
    metin = "ev evler evde"
    assert "".join(on_parcalama(metin)) == metin

def test_bosluk_ve_satir_sonu_kayipsiz():
    metin = "ev  evler\nevde "
    assert "".join(on_parcalama(metin)) == metin

def test_bos_metin():
    metin = ""
    assert "".join(on_parcalama(metin)) == metin
    
def test_kelime_sayilari():
    parcalar = ["ev", " ev", " evler", " evler"]
    beklenen = {
       (b'e', b'v'): 1,
        (b' ', b'e', b'v'): 1, 
        (b' ', b'e', b'v', b'l', b'e', b'r'): 2
    }
    assert kelime_sayilari(parcalar) == beklenen
def test_ikilileri_say():
    metin = "ev ev evler evler evler evlerimiz evde evde"
    kelimeler = kelime_sayilari(on_parcalama(metin))
    ikililer = ikilileri_say(kelimeler)

    assert ikililer[(b'e', b'v')] == 8
    assert ikililer[(b' ', b'e')] == 7
    assert ikililer[(b'v', b'l')] == 4

def test_birlestir_basit():
    kelimeler = {(" ", "e", "v", "l", "e", "r"): 3}
    ikili = ("e", "v")
    beklenen = {(" ", "ev", "l", "e", "r"): 3}
    assert birlestir(kelimeler, ikili) == beklenen

def test_birlestir_ust_uste_binme():
    kelimeler = {("a", "a", "a"): 1}
    ikili = ("a", "a")
    beklenen = {("aa", "a"): 1}
    assert birlestir(kelimeler, ikili) == beklenen

def test_train():
    metin = "ev ev evler evler evler evlerimiz evde evde"
    birlestirmeler = train(metin, 6)
    beklenen = [
    (b'e', b'v'),
    (b' ', b'ev'),
    (b' ev', b'l'),
    (b' evl', b'e'),
    (b' evle', b'r'),
    (b' ev', b'd'),
            ]
    assert birlestirmeler == beklenen 

def test_encode_decode_kayipsiz():
    birlestirmeler = train("ev ev evler evler evler evlerimiz evde evde", 6)

    metinler = [
        "Merhaba 😄",
        "中文 ve Türkçe",
        "ev ev evler evler evler evlerimiz evde evde",
        "kediler bahçede",
        "Ağaçlar, ışık ve İstanbul.",
        "ev  evler\nevde ",
        "",
    ]

    for metin in metinler:
        tokenler = encode(metin, birlestirmeler)                  # metni encode et
        assert decode(tokenler) == metin             # geri decode et ve karşılaştır
def test_encode_ornek():
    birlestirmeler = train("ev ev evler evler evler evlerimiz evde evde", 6)
    assert encode("ev evler evde", birlestirmeler) == [b'ev', b' evler', b' evd', b'e']

def test_tokenizer_sinifi():
    tok = Tokenizer()
    tok.egit("ev ev evler evler evler evlerimiz evde evde", 6)

    # 1. Numaralar doğru mu?
    assert tok.encode("ev evler evde") == [256, 260, 261, 101]

    # 2. Kayıpsız mı?
    metinler = ["ev evler evde", "Merhaba 😄", "Ağaçlar, ışık ve İstanbul.", ""]
    for metin in metinler:
        assert tok.decode(tok.encode(metin)) == metin
def test_kaydet_yukle(tmp_path):
    dosya = tmp_path / "tokenizer.json"           # 1. Geçici bir dosya yolu

    tok = Tokenizer()                              # 2. Orijinal tokenizer'ı eğit
    tok.egit("ev ev evler evler evler evlerimiz evde evde", 6)
    tok.kaydet(dosya)                              # 3. Dosyaya kaydet

    yeni_tok = Tokenizer()                         # 4. Boş, yeni bir tokenizer oluştur
    yeni_tok.yukle(dosya)                          # 5. Dosyadan yükle

    # 6. İkisi aynı mı?
    assert yeni_tok.birlestirmeler == tok.birlestirmeler
    assert yeni_tok.encode("ev evler evde") == tok.encode("ev evler evde")
def test_train_hizli_ayni_sonuc():
    metinler = [
        "ev ev evler evler evler evlerimiz evde evde",
        "aaaa aaaa aa bbb",
        "Ağaçlar, ışık ve İstanbul. Merhaba 😄",
    ]
    for metin in metinler:
        assert train_hizli(metin, 20) == train(metin, 20)
def test_on_parcalama_noktalama():
    ornekler = [
        (" kullanılmıştır.", [" kullanılmıştır", "."]),
        (" sistemi,",        [" sistemi", ","]),
        (" İstanbul'da",     [" İstanbul", "'da"]),
        (" 1923'te",         [" 1923", "'te"]),
    ]
    for metin, beklenen in ornekler:
        assert on_parcalama(metin) == beklenen

def test_encode_belgeler():
    tok = Tokenizer()
    tok.egit("ev ev evler evler evler evlerimiz evde evde", 6)

    belgeler = [
        "ev evler evde",
        "Merhaba 😄",
        "Ağaçlar, ışık ve İstanbul.",
    ]

    numaralar = tok.encode_belgeler(belgeler)

    assert numaralar[-1] == tok.son_id

  
    toplam_uzunluk = sum(len(tok.encode(belge)) for belge in belgeler)
    assert len(numaralar) == toplam_uzunluk + len(belgeler)

    son_id = tok.son_id
    son_id_sayisi = numaralar.count(son_id)
    assert son_id_sayisi == len(belgeler)  # Her belge için
    assert tok.decode(numaralar) == "ev evler evde<|son|>Merhaba 😄<|son|>Ağaçlar, ışık ve İstanbul.<|son|>"