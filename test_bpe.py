from bpe import on_parcalama


def test_basit_cumle_kayipsiz():
    metin = "ev evler evde"
    assert "".join(on_parcalama(metin)) == metin

def test_bosluk_ve_satir_sonu_kayipsiz():
    metin = "ev  evler\nevde "
    assert "".join(on_parcalama(metin)) == metin

def test_bos_metin():
    metin = ""
    assert "".join(on_parcalama(metin)) == metin