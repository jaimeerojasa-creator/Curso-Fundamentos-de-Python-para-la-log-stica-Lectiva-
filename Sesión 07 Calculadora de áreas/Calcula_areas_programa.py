# Archivo: programa_areas.py

from formulas_areas import calcular_area_triangulo, calcular_area_circulo

print("--- Calculemos áreas ---")

while True:
    print("\n¿Qué desea calcular?")
    print("1 - Calcular área de triángulo")
    print("2 - Calcular área de círculo")
    print("3 - Salir")
    
    opcion = input("Ingrese su opción: ")

    if opcion == "1":
        b = float(input("Ingrese la base: "))
        h = float(input("Ingrese la altura: "))
        
        resultado = calcular_area_triangulo(b, h)
        
        print(f"El área del triángulo es: {round(resultado, 2)}")

    elif opcion == "2":
        r = float(input("Ingrese el radio del círculo: "))
        
        resultado = calcular_area_circulo(r)
        
        print(f"El área del círculo es: {round(resultado, 2)}")

    elif opcion == "3":
        print("Cerrando programa...")
        break # Rompemos el ciclo while
        
    else:
        print("Opción no válida, intente de nuevo.")

print("Fin.")