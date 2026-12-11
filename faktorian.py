n = int(input("n:"))

if n < 0:
    print("Faktorial bilangan negatif tidak ada")
elif n ==0:
    hasil = 1
    proses =""
    for i in range(n, 0, -1):
        hasil *= i
        proses += str(i)
        if i !=1:
            proses += " x "
        print(f"{n}! = {proses} = {hasil}")
    