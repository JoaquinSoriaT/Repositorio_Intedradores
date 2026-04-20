edad_min = 999
nombre_min = "no hay jugadores con mas de 50 puntos"
categoria_min = ""
jugadores = "si"
vueltas = 0
contador_avanzado = 0
contador_plano = 0
contador_liftado = 0
contador_cortado = 0
consigna_uno = 0
acumulador_edad = 0
cantidad_jugadores_exp = 0

while jugadores == "si":
    
    nombre = input("nombre del jugador: ")

    #no especifica que validacion en edad
    edad = int(input("edad: "))
    while edad < 0:
        edad = int(input("edad: "))

    puntos = int(input("puntos: "))
    while puntos > 60 or puntos < 0:
        puntos = int(input("puntos: "))

    partidos_ganados = int(input("partidos gandos: "))
    while partidos_ganados > 35 or partidos_ganados < 0:
        partidos_ganados = int(input("partidos gandos: "))

    saque = input("tipo de saque: ")
    while saque != "plano" and saque != "liftado" and saque != "cortado":
        saque = input("tipo de saque: ")

    categoria = input("categoria: ")
    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input("categoria: ")
    
    vueltas += 1
  
    if categoria == "experto":
        cantidad_jugadores_exp += 1    
    elif categoria == "avanzado":
        acumulador_edad += edad
        contador_avanzado += 1           
    elif categoria == "elite":
        if saque == "plano":
            contador_plano += 1
            if edad > 25 or edad < 19:
                consigna_uno += 1
        elif saque == "liftado":
            contador_liftado += 1
        elif saque == "cortado":
            contador_cortado += 1

    if edad < edad_min and puntos > 50:
        edad_min = edad
        nombre_min = nombre
        categoria_min = categoria

    jugadores = input("ingresar otro jugador? (si/no): ")

if vueltas > 0:
    porcentaje_jugadores = (cantidad_jugadores_exp / vueltas) * 100
else:
    porcentaje_jugadores = 0

if contador_avanzado > 0:
    promedio_edad = acumulador_edad / contador_avanzado
else:
    promedio_edad = 0

if contador_plano > contador_liftado and contador_plano > contador_cortado:
    max_saque = "plano"
elif contador_liftado > contador_cortado:
    max_saque = "liftado"
else:
    max_saque = "cortado"

print(f" 1 - la cantidad de jugadores de esta categoria es {consigna_uno}")
print(f"el jugador de menor edad es:{nombre_min} - {categoria_min}")
print(f"el porcentaje de jugadores es: {porcentaje_jugadores} %")
print(f"promedio de edad: {promedio_edad}")
print(f"el saque mas usado es: {max_saque}")