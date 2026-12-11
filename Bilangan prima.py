n = int(input("Cari bilangan prima sampai: "))
daftar_prima = []

for bilangan in range(2, n + 1):
    adalah_prima = True
    for pembagi in range(2, int(bilangan ** 0.5) + 1):
        if bilangan % pembagi == 0:
            adalah_prima = False
            break
    if adalah_prima:
        daftar_prima.append(bilangan)

print(" ".join(map(str, daftar_prima)))
print(f"Ada {len(daftar_prima)} bilangan prima")
