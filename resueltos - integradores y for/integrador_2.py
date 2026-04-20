encuestas = 10
contador_uno = 0
contador_dos = 0
edad_max = 0
nombre_max = ""
tecnologia_max = ""

for i in range(encuestas):

    nombre = input("nombre del empleado:")
    
    edad = int(input("edad: "))
    while edad < 18:
        edad = int(input("edad: "))

    genero = input("genero:")
    while genero != "masculino" and genero != "femenino" and genero != "otro":
        genero = input("genero:")

    tecnologia = input("tecnologia: ")
    while tecnologia != "IA" and tecnologia != "RV" and tecnologia != "RA" and tecnologia != "IOT":
        tecnologia = input("tecnologia: ")

    if genero == "masculino" and (tecnologia == "IOT" or tecnologia == "IA") and edad <= 50 and edad >= 25:
        contador_uno += 1

    if (genero != "femenino" or (edad >= 33 and edad <= 40)) and tecnologia != "IA":
        contador_dos += 1
    
    if genero == "masculino":
        if edad > edad_max:
            edad_max = edad
            nombre_max = nombre
            tecnologia_max = tecnologia

porcentaje_empleados = (contador_dos / encuestas) * 100

print(f" 1 - la cantidad de empleados es: {contador_uno}")
print(f" 2 - el porcentaje de empleados es: {porcentaje_empleados} %")

if edad_max > 0:
    print(f" 3 - empleados de genero masculino de mayor edad: {nombre_max} , tecnologia: {tecnologia_max} , edad: {edad_max} ")
else:
    print("no se ingresaron masculinos")