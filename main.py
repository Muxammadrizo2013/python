ism = "Muxammadrizo"
familiya = "Xikmatov"

natija = (ism + " " + familiya).upper()
print("Natija:", natija)

gap = "Men Python o‘rganyapman"

harf_soni = len(gap.replace(" ", ""))
print("Gapda", harf_soni, "ta harf bor.")

matn = "Men bugun maktabga bordim"
soz = "maktabga"

indeks = matn.find(soz)
if indeks != -1:
    print(f"So‘z '{soz}' {indeks}-indeksta joylashgan.")
else:
    print("Bu so‘z matnda yo‘q.")

    matn = "Men dasturlashni yaxshi ko‘raman"

natija = matn.replace(" ", "")
print("Natija:", natija)

matn = "Men Python o‘rganyapman"

sozlar = matn.split()
teskari = " ".join(reversed(sozlar))
print("Natija:", teskari)