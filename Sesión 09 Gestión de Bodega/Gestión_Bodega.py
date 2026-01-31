# PROGRAMA PRINCIPAL GESTION DE BODEGA
import modulo_funciones as mf

def menu_principal():
    print("\n" + "="*50)
    print("   GESTION DE BODEGA - LISTA DE DICCIONARIOS")
    print("="*50)
    print("Cada articulo se almacena como un diccionario")
    print("Ejemplo: {'codigo': 101, 'nombre': 'Laptop', ...}")
    print("="*50)

def ejecutar_programa():
    # INVENTARIO: Lista que contendra diccionarios
    inventario = []  # ← Lista de diccionarios
    
    menu_principal()
    
    while True:
        print("\n--- MENU DE OPCIONES ---")
        print("1. Agregar nuevo articulo (diccionario)")
        print("2. Buscar articulo por codigo")
        print("3. Modificar stock de articulo")
        print("4. Eliminar articulo del inventario")
        print("5. Mostrar todos los articulos (diccionarios)")
        print("6. Salir del sistema")
        
        opcion = input("\nSeleccione opcion (1-6): ").strip()
        
        if opcion == "1":
            print("\n--- AGREGAR NUEVO DICCIONARIO-ARTICULO ---")
            try:
                codigo = int(input("Codigo numerico: "))
                
                if not mf.validar_codigo_unico(inventario, codigo):
                    print("Error: Ya existe un articulo con ese codigo")
                    continue
                    
                nombre = input("Nombre del articulo: ").strip()
                stock = int(input("Cantidad en stock: "))
                unidad = input("Unidad/Departamento: ").strip()
                
                # Crear el diccionario del articulo
                nuevo_articulo = mf.crear_articulo(codigo, nombre, stock, unidad)
                
                # Agregar el diccionario a la lista
                inventario.append(nuevo_articulo)
                print(f"\nSe ha agregado el diccionario-articulo:")
                mf.mostrar_info_articulo(nuevo_articulo)
                
            except ValueError:
                print("Error: Codigo y stock deben ser numericos")
                
        elif opcion == "2":
            if not inventario:
                print("Inventario vacio")
                continue
                
            try:
                codigo_buscar = int(input("\nIngrese codigo a buscar: "))
                articulo_encontrado = mf.buscar_articulo_por_codigo(inventario, codigo_buscar)
                
                if articulo_encontrado:
                    mf.mostrar_info_articulo(articulo_encontrado)
                else:
                    print("No se encontro ningun articulo con ese codigo")
                    
            except ValueError:
                print("Error: El codigo debe ser numerico")
                
        elif opcion == "3":
            if not inventario:
                print("Inventario vacio")
                continue
                
            try:
                codigo_modificar = int(input("\nCodigo del articulo a modificar: "))
                articulo_dict = mf.buscar_articulo_por_codigo(inventario, codigo_modificar)
                
                if articulo_dict:
                    print(f"\nArticulo encontrado: {articulo_dict['nombre']}")
                    print(f"Stock actual: {articulo_dict['stock']}")
                    
                    nuevo_stock = int(input("Nuevo valor de stock: "))
                    # Modificar el diccionario
                    articulo_dict = mf.modificar_stock_articulo(articulo_dict, nuevo_stock)
                    print("Stock actualizado en el diccionario del articulo")
                else:
                    print("Articulo no encontrado")
                    
            except ValueError:
                print("Error: Los valores deben ser numericos")
                
        elif opcion == "4":
            if not inventario:
                print("Inventario vacio")
                continue
                
            try:
                codigo_eliminar = int(input("\nCodigo del articulo a eliminar: "))
                articulo_dict = mf.buscar_articulo_por_codigo(inventario, codigo_eliminar)
                
                if articulo_dict:
                    print(f"\nArticulo a eliminar:")
                    mf.mostrar_info_articulo(articulo_dict)
                    
                    confirmar = input("\n¿Confirmar eliminacion? (s/n): ").strip().lower()
                    if confirmar == "s":
                        inventario = mf.eliminar_articulo_lista(inventario, articulo_dict)
                        print("Diccionario-articulo eliminado de la lista")
                    else:
                        print("Operacion cancelada")
                else:
                    print("Articulo no encontrado")
                    
            except ValueError:
                print("Error: El codigo debe ser numerico")
                
        elif opcion == "5":
            mf.mostrar_inventario_completo(inventario)
            
        elif opcion == "6":
            print("\n" + "="*50)
            print("  RESUMEN FINAL:")
            print(f"  Total de diccionarios-articulos: {len(inventario)}")
            print("  Estructura usada: lista de diccionarios")
            print("  Gracias por usar el sistema")
            print("="*50)
            break
            
        else:
            print("Opcion no valida. Seleccione 1-6")

# Punto de inicio
if __name__ == "__main__":
    ejecutar_programa()