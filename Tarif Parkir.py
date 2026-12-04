# Tugas 3: Tarif Parkir
jenis = input("Jenis kendaraan (motor/mobil/truk): ")
lama = int(input("Lama parkir (jam): "))

if jenis == "motor":
    tarif_per_jam = 2000
elif jenis == "mobil":
    tarif_per_jam = 5000
elif jenis == "truk":
    tarif_per_jam = 10000
else:
    print("Jenis kendaraan tidak dikenal")
    exit()

biaya = tarif_per_jam * lama
biaya_maksimal = 20000

if biaya > biaya_maksimal:
    biaya = biaya_maksimal

print(f"Biaya parkir: Rp{biaya:,}")
