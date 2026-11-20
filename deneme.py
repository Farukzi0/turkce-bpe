import bpe

birlestirmeler = bpe.train("ev ev evler evler evler evlerimiz evde evde", 6)
vocab = bpe.vocab_olustur(birlestirmeler)
ters_vocab = {token: numara for numara, token in vocab.items()}

metin = "ev evler evde"
tokenler = bpe.encode(metin, birlestirmeler)
numaralar = bpe.numaralara_cevir(tokenler, ters_vocab)
print(numaralar)

geri = bpe.decode(bpe.tokenlere_cevir(numaralar, vocab))
print(geri == metin)