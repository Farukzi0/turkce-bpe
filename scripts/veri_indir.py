from pathlib import Path

from datasets import load_dataset

KOK = Path(__file__).resolve().parent.parent
VERI = KOK / "data" / "wiki_tr.txt"

ds = load_dataset("wikimedia/wikipedia", "20231101.tr", split="train", streaming=True)

hedef_karakter = 20_000_000
toplam = 0

VERI.parent.mkdir(exist_ok=True)
with open(VERI, "w", encoding="utf-8") as f:
    for makale in ds:
        f.write(makale["text"] + "\n\n")
        toplam += len(makale["text"])
        if toplam >= hedef_karakter:
            break

print("Yazılan karakter:", toplam)
