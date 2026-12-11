n = int(input("Sampai angka berapa: "))
total = 0

for i in range(1, n + 1):
    print(i, end=" ")
    total += i

print(f"\nJumlah 1 sampai {n} = {total}")
