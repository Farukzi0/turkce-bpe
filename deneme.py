import bpe

tok = bpe.Tokenizer()
tok.egit("ev ev evler evler evler evlerimiz evde evde", 6)
tok.kaydet("tokenizer.json")