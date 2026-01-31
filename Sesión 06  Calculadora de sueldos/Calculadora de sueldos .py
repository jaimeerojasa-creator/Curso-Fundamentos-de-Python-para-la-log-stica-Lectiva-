continuar = "s"

while continuar.lower() == "s":
    # Ingreso del sueldo bruto
    sueldo_bruto = int(input("\nIngrese el sueldo bruto del empleado: "))

    # Primero calculamos el Bono (porque es parte del monto a descontar)
    bono = 0
    
    # La condición sigue basándose en el sueldo bruto original
    if sueldo_bruto < 600000:
        bono = 20000
    elif sueldo_bruto <= 900000:
        bono = 25000
    else:
        bono = 30000

    # Sumamos para obtener el "Total Haberes" (Monto total antes de descuento)
    total_haberes = sueldo_bruto + bono

    # Calculamos el descuento sobre el TOTAL
    descuento = total_haberes * 0.215
    
    # Cálculo final: Total menos el descuento
    sueldo_liquido = total_haberes - descuento

    # Redondeado
    sueldo_liquido = round(sueldo_liquido)
    
    # Salida de datos
    print(f"El bono asignado es: ${bono}")
    print(f"El descuento aplicado (21.5%) es: ${round(descuento)}") # para ver cuánto se descontó
    print(f"El sueldo líquido a pagar es: ${sueldo_liquido}")

    continuar = input("\n¿Desea procesar otro empleado? (s/n): ")

print("¡Programa finalizado!")