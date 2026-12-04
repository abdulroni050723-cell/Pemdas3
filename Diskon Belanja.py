# Tugas 6: Diskon Belanja
total_belanja = int(input("Total belanja: "))
member = input("Member (y/n): ").lower()

if total_belanja >= 500000:
    diskon_persen = 15
elif total_belanja >= 250000:
    diskon_persen = 10
else:
    diskon_persen = 0

if member == "y":
    diskon_persen += 5

potongan = total_belanja * diskon_persen / 100
total_bayar = total_belanja - potongan

print(f"Diskon : {diskon_persen}%")
print(f"Bayar : Rp{total_bayar:,}")
