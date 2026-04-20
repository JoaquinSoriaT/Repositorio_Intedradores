total = 0
descuento = 0
cantidad_total = 0
descuento_efectivo = 0
venta_max = 0
acumulador_precios = 0
contador_efectivo = 0
contador_tarjeta = 0
contador_transferencia = 0
cantidad_ventas = 25

for i in range (cantidad_ventas):

    tipo_producto = input("tipo de producto: ")
    while tipo_producto != "alimento" and tipo_producto != "limpieza" and tipo_producto != "perfumeria":
        tipo_producto = input("tipo de producto: ")

    cantidad = int(input("cantidad de unidades vendidas: "))    
    while cantidad > 20 or cantidad < 1:
        cantidad = int(input("cantidad de unidades vendidas: "))

    precio_unitario = int(input("precio unitario: "))    
    while precio_unitario <= 0:
        precio_unitario = int(input("precio unitario: "))

    forma_pago = input("forma de pago: ")   
    while forma_pago != "efectivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
        forma_pago = input("forma de pago: ")

    subtotal = cantidad * precio_unitario

    if forma_pago == "efectivo":
        contador_efectivo += 1
        descuento_efectivo += subtotal * 0.05
    elif forma_pago == "tarjeta":
        contador_tarjeta += 1
    elif forma_pago == "transferencia":
        contador_transferencia += 1
    
    if forma_pago == "tarjeta":
        if subtotal > venta_max:
            venta_max = subtotal
    
    total += subtotal
    cantidad_total += cantidad
    acumulador_precios += precio_unitario

if cantidad_total > 400:
    descuento =  total * 0.20
elif cantidad_total > 200:
    descuento = total * 0.10

if contador_efectivo > contador_tarjeta and contador_efectivo > contador_transferencia:
    max_metodo_pago = "efectivo"
elif contador_tarjeta > contador_efectivo and contador_tarjeta > contador_transferencia:
    max_metodo_pago = "tarjeta"
else:
    max_metodo_pago = "transferencia"

total_descontado = total - descuento - descuento_efectivo
promedio_precios = acumulador_precios / cantidad_ventas


print(f" 1 - importe total bruto: {total}")
print(f" 2 - importe total con descuentos aplicados: {total_descontado}")
print(f" 3 - venta maxima: {venta_max}")
print(f" 4 - promedio de precios unitarios: {promedio_precios}")
print(f" 5 - forma de pago mas utilizada: {max_metodo_pago}")
    
