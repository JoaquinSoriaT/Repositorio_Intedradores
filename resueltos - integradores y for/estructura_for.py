# 1
"""
for i in range (1,11):
    print(i)
"""
# 2
"""
for i in range (10,0,-1):
    print(i)
"""
# 3
"""
numero = int(input("numero: "))
for i in range (0,numero + 1):
    print(i)
"""
# 4
"""
numero = int(input("numero: "))
for i in range(11):
    tabla = numero * i
    print(tabla)
"""
# 5
"""
bandera = True
contador = 0
suma = 0

for i in range(10):
    if bandera == True:
        numero = int(input(f"ingresa dato numero {i+1} o  marca 0 para terminar:"))
        if numero == 0:
            bandera = False
        else:
            suma += numero
            contador += 1
if contador > 0:       
    promedio = (suma / contador)
    print(f"la suma de numeros es: {suma} y el promedio es: {promedio}")
else:
    print("no ingresaste numeros")
"""
# 6
"""
for i in range(1,11):
    numeros = 3 * i
    print (numeros)
"""
# 7
"""
for i in range (1,51):
    if i % 2 == 0:
        print(i)
"""
# 8
"""
numero = int(input("numero: "))
for i in range(1,numero + 1):
    for j in range(1,i+1):
        print(j,end="")
    print("")
"""
# no supe hacerlo sin el end para que tenga forma piramidal
# 9
"""
contador_divisores = 0
numero = int(input("numero: "))

for i in range(1,numero + 1):
    if numero % i == 0:
        print(i)
        contador_divisores += 1

print(f"cantidad total de divisores hasta el numero son: {contador_divisores}")
"""
# 10
"""
numero = int(input("numero: "))
contador = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        contador += 1

if contador == 2:
    print("Es primo")
else:
    print("No es primo")
"""
# 11
"""
cantidad_primos = 0
contador_primos = 0
numero = int(input("ingresa un numero: "))

for i in range(1,numero + 1):
    contador_divisor = 0
    for j in range(1,i + 1):
        if i % j == 0:
            contador_divisor += 1
    if contador_divisor == 2:
        print(i)
        contador_primos += 1

print(f"cantidad de primos: {contador_primos}")
"""
       