jumlah_barang = 0
total_barang = 0

while True:
    harga = int(input("Harga barang(0 untuk selesai): "))
    if harga == 0:
        break
    jumlah_barang += 1
    total_barang += harga

print(f"jumlah barang : {jumlah_barang}")
print(f"total belanja : Rp{total_belanja:,}".replace("," ","))