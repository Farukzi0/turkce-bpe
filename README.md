# Türkçe BPE Tokenizer

Sıfırdan, saf Python ile yazılmış byte düzeyinde bir BPE (Byte Pair Encoding) tokenizer. Türkçe Wikipedia üzerinde 10.000 birleştirmeyle eğitildi. Öğrenmek amacıyla yazıldı.

## Özellikler

- Byte düzeyinde çalışır: her metin kayıpsız olarak encode/decode edilir (emoji, Çince vb. dahil)
- Türkçeye uygun ön parçalama: noktalama ve kesme işaretiyle gelen ekler ayrılır (`İstanbul'da` → `İstanbul` + `'da`)
- Heap tabanlı hızlı eğitim
- Belge sonu için özel `<|son|>` tokeni
- Kaydetme / yükleme (JSON)

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Kullanım

```python
from turkce_bpe import Tokenizer

tok = Tokenizer()
tok.yukle("modeller/tr_10k.json")

numaralar = tok.encode("İşletim sistemi, donanımı yöneten bir programdır.")
print(tok.decode(numaralar))
```

Örnek bölme:

```
İş | let | im |  sistemi | , |  donan | ımı |  yönet | en |  bir |  program | dır | .
```

## Kendin eğitmek için

Proje kök klasöründen:

```bash
python -m scripts.veri_indir   # Türkçe Wikipedia'dan ~20M karakter indirir → data/
python -m scripts.egit_tr      # 10k birleştirmeyle eğitir → modeller/tr_10k.json
python -m scripts.incele       # öğrenilen tokenleri ve örnek bölmeleri gösterir
```

## Testler

```bash
pytest
```
