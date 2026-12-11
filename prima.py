n = int(input("Cari bilangan prima sampai: "))
daftar_prims = []

for bilangan in range(2, n + 1):
    adalah_prima = True
    for pembagian in range(2, int(bilangan ** 0.5) + 1):
        if bilangan % pembagian == 0:
            adalah_prima = False
            break
    if adalah_prima:
        daftar_prima.append(bilangan)

print(" ".join(maf(str, daftar_prima)))
print(f"Anda {len(daftar_prima)} bilangan prima")