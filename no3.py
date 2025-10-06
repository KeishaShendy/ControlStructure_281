# Program mencetak deret Fibonacci hingga n

n = int(input("Masukkan jumlah bilangan Fibonacci: "))

a, b = 0, 1  # Dua bilangan pertama

print("Deret Fibonacci:")
for i in range(n):
    print(a, end=" ") 
    a, b = b, a + b     