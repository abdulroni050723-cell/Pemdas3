jumlah_barang = 0
total_belanja = 0

while True:
    harga = int(input("Harga barang (0 untuk selesai): "))
    if harga == 0:
        break
    jumlah_barang += 1
    total_belanja += harga

print(f"Jumlah barang : {jumlah_barang}")
print(f"Total belanja : Rp{total_belanja:,}".replace(",", "."))