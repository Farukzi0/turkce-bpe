from bpe import encode, decode, train

birlestirmeler = train("ev ev evler evler evler evlerimiz evde evde", 6)
print(encode("ev evler evde", birlestirmeler))
print(encode(" kediler", birlestirmeler))