from datasets import load_dataset

ds = load_dataset("wikimedia/wikipedia", "20231101.tr", split="train", streaming=True)

hedef_karakter = 20_000_000   # Yaklaşık 20 milyon karakter
toplam = 0

with open("wiki_tr.txt", "w", encoding="utf-8") as f:
    for makale in ds:
        f.write(makale["text"] + "\n\n")
        toplam += len(makale["text"])
        if toplam >= hedef_karakter:
            break

print("Yazılan karakter:", toplam)