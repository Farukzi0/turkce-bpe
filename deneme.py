import bpe

birlestirmeler = bpe.train("ev ev evler evler evler evlerimiz evde evde", 6)
for sira, ikili in enumerate(birlestirmeler, 1):
    print(sira, ikili)

tok = bpe.Tokenizer()
tok.egit("ev ev evler evler evler evlerimiz evde evde", 6)
print(bpe.encode("ev evler evde", birlestirmeler))
print(tok.encode("ev evler evde"))