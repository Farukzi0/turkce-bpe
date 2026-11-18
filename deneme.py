from bpe import train

birlestirmeler = train("ev ev evler evler evler evlerimiz evde evde", 6)
for sira, ikili in enumerate(birlestirmeler, 1):
    print(sira, ikili)