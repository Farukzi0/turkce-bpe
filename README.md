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

## Büyük tokenizer'larla karşılaştırma

Eğitimde kullanılmayan Türkçe Wikipedia test metni (2 milyon karakter, 253 bin kelime) üzerinde:

| Tokenizer | Sözlük | Token | Token/kelime | Byte/token | Süre |
|---|---|---|---|---|---|
| **turkce_bpe (10k)** | 10.257 | **494.386** | **1,95** | **4,42** | 0,92 sn |
| GPT-4 (cl100k) | 100.277 | 785.536 | 3,10 | 2,78 | 0,14 sn |
| GPT-4o (o200k) | 200.019 | 593.499 | 2,34 | 3,68 | 0,11 sn |

20 kat küçük sözlükle Türkçe metni GPT-4o'dan %17, GPT-4'ten %37 daha az tokenle ifade ediyor. Hızda ise Rust ile yazılmış tiktoken 6-8 kat önde.

```
turkce_bpe: İstanbul | 'da |  yaşayan |  öğrenciler |  sınav | lara |  hazır | lan | ıyor | .
GPT-4:      İ | stanbul | 'd | a |  yaş | ayan |  ö | ğ | renc | iler |  s | ı | nav | l | ara |  haz | ı | rl | an | ı | yor | .
GPT-4o:     İ | stanbul | 'd | a |  yaşayan |  öğrenc | iler |  sın | av | lara |  hazırlan | ıyor | .
```

Not: GPT tokenizer'ları onlarca dil ve kod için eğitildi, bu ise yalnızca Türkçe için; karşılaştırma bu yüzden Türkçe lehine.

## Kendin eğitmek için

Proje kök klasöründen:

```bash
python -m scripts.veri_indir   # Türkçe Wikipedia'dan ~20M karakter indirir → data/
python -m scripts.egit_tr      # 10k birleştirmeyle eğitir → modeller/tr_10k.json
python -m scripts.incele       # öğrenilen tokenleri ve örnek bölmeleri gösterir
python -m scripts.karsilastir  # GPT-4 / GPT-4o ile karşılaştırır
```

## Sınırlamalar

- Yalnızca ~20 milyon karakterlik Türkçe Wikipedia metniyle eğitildi. Kod, sosyal medya dili, konuşma dili ve diğer dillerde verimi düşer.
- Sözlük küçük (10.000 birleştirme + 256 byte + `<|son|>`).
- Saf Python olduğu için Rust ile yazılmış tiktoken'dan 6-8 kat yavaş.
- Öğrenme amaçlı bir projedir; üretim ortamında kullanım için tasarlanmadı. API ve model dosyası biçimi ileride değişebilir.

## Yapay zekâ desteği

Encode yöntemi, yapay zekâ (Claude) önerisi üzerine değiştirildi: birleştirmeleri sırayla tek tek denemek yerine her adımda parçadaki en erken öğrenilmiş ikili birleştiriliyor ve kodlanan parçalar önbellekte tutuluyor. Sonuç aynı kalırken encode yaklaşık 350 kat hızlandı (50 bin karakterde 16 sn → 0,045 sn).

## Testler

```bash
pytest
```
