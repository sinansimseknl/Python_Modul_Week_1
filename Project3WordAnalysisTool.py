# Project 3: Word Analysis Tool
# Practice string methods, loops, conditions, lists, and sets.

# Ask the user for a sentence.

# Analyze:

# Character count (excluding spaces)
# Word count
# Unique words (set)
# Longest word
# Hint: Use split(), len(), set().

cumle = input("Bir cümle girin: ")

karakter_sayisi = len(cumle.replace(" ", ""))

kelimeler = cumle.split()
kelime_sayisi = len(kelimeler)

benzersiz_kelimeler = set(kelimeler)

en_uzun = ""
for kelime in kelimeler:
    if len(kelime) > len(en_uzun):
        en_uzun = kelime

print("Boşluk hariç karakter sayisi:", karakter_sayisi)
print("Kelime sayisi:", kelime_sayisi)
print("Benzersiz kelimeler:", benzersiz_kelimeler)
print("En uzun kelime:", en_uzun)
