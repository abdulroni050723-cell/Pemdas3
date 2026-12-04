# Tugas 4: Menu Kalkulator
print("1. Tambah  2. Kurang  3. Kali  4. Bagi")
pilihan = int(input("Pilih menu (1-4): "))

match pilihan:
    case 1:
        a = float(input("Angka 1: "))
        b = float(input("Angka 2: "))
        print(f"Hasil: {a + b}")
    case 2:
        a = float(input("Angka 1: "))
        b = float(input("Angka 2: "))
        print(f"Hasil: {a - b}")
    case 3:
        a = float(input("Angka 1: "))
        b = float(input("Angka 2: "))
        print(f"Hasil: {a * b}")
    case 4:
        a = float(input("Angka 1: "))
        b = float(input("Angka 2: "))
        if b == 0:
            print("Tidak bisa dibagi nol")
        else:
            print(f"Hasil: {a / b}")
    case _:
        print("Menu tidak tersedia")
