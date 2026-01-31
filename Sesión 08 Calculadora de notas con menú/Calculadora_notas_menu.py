from funcion_validar import pedir_nota_validada 

notas = []

while True:
    print("\n--- GESTOR DE NOTAS ---")
    print("1 - Agregar nota")
    print("2 - Quitar nota")
    print("3 - Mostrar notas")
    print("4 - Mostrar promedio")
    print("5 - Terminar")
    
    opcion = input("Seleccione una opción: ")

    # --- Opción 1: Agregar nota ---
    if opcion == "1":
        try:
            cantidad = int(input("¿Cuántas notas desea ingresar?: "))
            if cantidad > 0:
                for i in range(cantidad):
                    # Se llama a la función externa
                    nota_ok = pedir_nota_validada(i + 1) 
                    notas.append(nota_ok) # .append() agrega al final, manteniendo el orden
                
                print("\n--- Carga finalizada ---")
                print(f"Las notas ingresadas son: {notas}")
            else:
                print("La cantidad debe ser mayor a 0.")
        except ValueError:
            print("Error: La cantidad debe ser un número entero.")

    # --- Opción 2: Quitar nota ---
    elif opcion == "2":
        if len(notas) == 0:
            print("¡La lista está vacía! No hay nada que borrar.")
        else:
            # Mostramos las notas en su orden original
            print(f"Notas actuales: {notas}")
            try:
                nota_borrar = float(input("¿Qué nota desea eliminar?: "))
                
                if nota_borrar in notas:
                    # Borra la primera aparición de esa nota (respetando el orden)
                    notas.remove(nota_borrar)
                    print(f"Nota {nota_borrar} eliminada.")
                else:
                    print("Error: Esa nota no está en la lista.")
            except ValueError:
                print("Error: Debes ingresar un número válido (ej: 4.0).")

    # --- Opción 3: Mostrar notas ---
    elif opcion == "3":
        if len(notas) > 0:
            # IMPRIMIMOS LA LISTA DIRECTAMENTE para respetar el orden de ingreso
            print(f"Listado de notas: {notas}")
            print(f"Cantidad total de notas: {len(notas)}")
        else:
            print("La lista está vacía.")

    # --- Opción 4: Promedio ---
    elif opcion == "4":
        if len(notas) > 0:
            suma_total = sum(notas)
            cantidad = len(notas)
            promedio = suma_total / cantidad
            print(f"El promedio actual es: {round(promedio, 2)}")
        else:
            print("No se puede calcular el promedio (no hay notas).")

    # --- Opción 5: Salir ---
    elif opcion == "5":
        print("Cerrando el sistema...")
        break

    else:
        print("Opción inválida.")