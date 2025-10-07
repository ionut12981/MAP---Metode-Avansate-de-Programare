#EXERCITIUL 1
# suma = 0
# for i in range(101):
#     suma = suma + i

# print("Suma numerelor 1-100 este: ",suma)

#EXERCITIUL 2
# produs = 1
# i = 1
# while i <= 10:
#     produs = produs*i
#     i += 1

# print("Produsl numerelor 1-10 este: ",produs)

#EXERCITIUL 3
# numaratoare = 0
# numar = 1
# print("Lista de numere impare este: ")

# while numaratoare < 20:
#     print(">",numar)
#     numaratoare = numaratoare + 1
#     numar = numar + 2

#EXERCITIUL 4
# a = int(input())
# b = int(input())

# i = a 
# while a%i != 0 or b%i != 0:
#     i -= 1
# print(i)

#EXERCITIUL 5
# n = int(input())
# i = 1 #numar de executari
# rezultat = 1

# while i <= n:
#     rezultat = rezultat * i
#     i += 1
    
# print("Rezultatul lui ", n,"! este: ", rezultat)

#EXERCITIUL 6
# num = int(input("Introduceți un număr: "))

# if num < 2:
#     print(num, "nu este un număr prim.")
# else:
#     prim = True
#     for i in range(2, num):
#         if num % i == 0:
#             prim = False
#             break
#     if prim:
#         print(num, "este un număr prim.")
#     else:
#         print(num, "nu este un număr prim.")

#EXERCITIUL 7
# n = int(input("Intodu un numar intre 1-7: "))

# if n == 1:
#     print("Luni :)) ")
# if n == 2:
#     print("Marti :)) ")
# if n == 3:
#     print("Miercuri :)) ")
# if n == 4:
#     print("Joi :)) ")
# if n == 5:
#     print("Vineri :)) ")
# if n == 6:
#     print("Sambata :)) ")
# if n == 7:
#     print("Duminica :)) ")
# if n > 7:
#     print("Invalid! Urmatoarea data, te rog sa alegi de la 1-7.")

#EXERCITIUL 8
# n = int(input("Introdu un numar: "))

# if n%2 == 0:
#     print("Este PAR")
# else:
#     print("Este IMPAR")

#EXERCITIUL 9
# an = int(input("Introdu un an: "))

# if an%4 == 0 and an%100 != 0:
#     print("Este an bisect")
# else:
#     print("Nu este an bisect")

#EXERCITIUL 10
# a = int(input("Introdu primul numar: "))
# b = int(input("Introdu al doilea numar: "))
# rezultat = a + b

# print("Rezultatul este: ",rezultat)

#EXERCITIUL 11
# num = int(input("Introdu un numar intreg: "))

# if num<0:
#     print("Numarul este negativ")
# if num>0:
#     print("Numarul este pozitiv")
# if num == 0:
#     print("Numarul este neutru")

#EXERCITIUL 12
# n = int(input("Introduceti nr de termeni: "))
# a = 0
# b = 1
# count = 0

# while count < n:
#     print(a, end=" ")  
#     c = a + b
#     a = b
#     b = c
#     count += 1

#EXERCITIUL 13
# numere = input("Introdu numerele separate prin spațiu: ").split()
# numere = [int(x) for x in numere]

# suma = sum(numere)
# media = suma / len(numere)

# print("Suma numerelor este:", suma)
# print("Media numerelor este:", media)

#EXERCITIUL 14
# numere = input("Introdu numerele separate prin spațiu: ").split()
# numere = [int(x) for x in numere]

# minim = min(numere)
# maxim = max(numere)

# print("Cel mai mic număr este:", minim)
# print("Cel mai mare număr este:", maxim)

#EXERCITIUL 15
# numere = []
# for i in range(8):
#     x = int(input(f"Introdu elementul {i + 1}: "))
#     numere.append(x)

# n = len(numere)
# for i in range(n - 1):
#     for j in range(0, n - i - 1):
#         if numere[j] > numere[j + 1]:
#             numere[j], numere[j + 1] = numere[j + 1], numere[j]

# print("Vectorul sortat este:", numere)

#EXERCITIUL 16
# import math

# a = float(input("Introduceți coeficientul a: "))
# b = float(input("Introduceți coeficientul b: "))
# c = float(input("Introduceți coeficientul c: "))

# if a == 0:
#     print("Ecuatia nu este de gradul al doilea.")
# else:
#     delta = b**2 - 4*a*c

#     if delta > 0:
#         x1 = (-b + math.sqrt(delta)) / (2*a)
#         x2 = (-b - math.sqrt(delta)) / (2*a)
#         print("Ecuatia are doua rădăcini reale distincte:")
#         print("x1 =", x1)
#         print("x2 =", x2)
#     elif delta == 0:
#         x = -b / (2*a)
#         print("Ecuatia are o singură rădăcină reală dublă:")
#         print("x =", x)
#     else:
#         parte_reala = -b / (2*a)
#         parte_imaginara = math.sqrt(-delta) / (2*a)
#         print("Ecuatia are doua rădăcini complexe conjugate:")
#         print(f"x1 = {parte_reala} + {parte_imaginara}i")
#         print(f"x2 = {parte_reala} - {parte_imaginara}i")

#EXERCITIUL 17
# a = float(input("Introdu unghiul a: "))
# b = float(input("Introdu unghiul b: "))
# c = float(input("Introdu unghiul c: "))

# if a > 0 and b > 0 and c > 0 and (a + b + c == 180):
#     print("Unghiurile pot forma un triunghi.")
# else:
#     print("Unghiurile NU pot forma un triunghi.")