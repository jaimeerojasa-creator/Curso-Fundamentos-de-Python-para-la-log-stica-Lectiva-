# ============================================
# MODULO DE FUNCIONES PARA GESTION DE BODEGA
# ============================================

import os

# Nombre del archivo para guardar los datos (misma carpeta del módulo)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_INVENTARIO = os.path.join(BASE_DIR, "inventario.txt")

# ========== FUNCIONES BASICAS ==========

def crear_articulo(codigo, nombre, stock, unidad):
    # Crea un diccionario para un articulo
    return {
        "codigo": int(codigo),
        "nombre": nombre,
        "stock": int(stock),
        "unidad": unidad
    }

def buscar_articulo(inventario, codigo):
    # Busca un articulo por codigo
    for articulo in inventario:
        if articulo["codigo"] == codigo:
            return articulo
    return None

def mostrar_articulo(articulo):
    # Muestra un articulo formateado
    print(f"Codigo: {articulo['codigo']}")
    print(f"Nombre: {articulo['nombre']}")
    print(f"Stock:  {articulo['stock']}")
    print(f"Unidad: {articulo['unidad']}")

def validar_codigo_unico(inventario, codigo):
    # Verifica que el codigo no exista
    return buscar_articulo(inventario, codigo) is None

# ========== FUNCIONES DE ARCHIVO ==========

def cargar_desde_archivo():
    # Carga el inventario desde el archivo
    
    inventario = []
    
    try:
        with open(ARCHIVO_INVENTARIO, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea:  # Ignorar lineas vacias
                    partes = linea.split('|')
                    if len(partes) == 4:
                        codigo, nombre, stock, unidad = partes
                        articulo = crear_articulo(codigo, nombre, stock, unidad)
                        inventario.append(articulo)
        
        print(f"Datos cargados desde '{ARCHIVO_INVENTARIO}'")
        
    except FileNotFoundError:
        # Si el archivo no existe, se empieza con lista vacia
        print(f"Archivo '{ARCHIVO_INVENTARIO}' no encontrado.")
        print("Se inicia con inventario vacio.")
    
    except Exception as e:
        print(f"Error al cargar archivo: {e}")
        print("Se inicia con inventario vacio.")
    
    return inventario

def guardar_en_archivo(inventario):
    # Guarda el inventario en el archivo
    
    try:
        with open(ARCHIVO_INVENTARIO, 'w', encoding='utf-8') as archivo:
            for articulo in inventario:
                linea = f"{articulo['codigo']}|{articulo['nombre']}|{articulo['stock']}|{articulo['unidad']}\n"
                archivo.write(linea)
        
        print(f"Datos guardados en '{ARCHIVO_INVENTARIO}'")
        return True
        
    except Exception as e:
        print(f"Error al guardar archivo: {e}")
        return False

# ========== FUNCIONES DE MENU ==========

def mostrar_inventario(inventario):
    # Muestra todo el inventario
    
    if not inventario:
        print("\nEl inventario esta vacio.")
        return
    
    print("\n" + "="*60)
    print("               INVENTARIO COMPLETO")
    print("="*60)
    print(f"{'CODIGO':<8} {'NOMBRE':<20} {'STOCK':<10} {'UNIDAD':<15}")
    print("-"*60)
    
    # Ordenar por codigo
    inventario_ordenado = sorted(inventario, key=lambda x: x["codigo"])
    
    for art in inventario_ordenado:
        print(f"{art['codigo']:<8} {art['nombre']:<20} {art['stock']:<10} {art['unidad']:<15}")
    
    print(f"\nTotal de articulos: {len(inventario)}")

def agregar_nuevo_articulo(inventario):
    # Agrega un nuevo articulo
    
    print("\n--- AGREGAR NUEVO ARTICULO ---")
    
    try:
        codigo = int(input("Codigo numerico: "))
        
        # Verificar que el codigo no exista
        if not validar_codigo_unico(inventario, codigo):
            print("Error: Ya existe un articulo con ese codigo.")
            return inventario
        
        nombre = input("Nombre: ").strip()
        stock = int(input("Stock: "))
        unidad = input("Unidad/Departamento: ").strip()
        
        # Crear el nuevo articulo
        nuevo = crear_articulo(codigo, nombre, stock, unidad)
        inventario.append(nuevo)
        
        print("Articulo agregado exitosamente.")
        
    except ValueError:
        print("Error: Codigo y stock deben ser numeros.")
    
    return inventario

def buscar_articulo_menu(inventario):
    # Busca un articulo por codigo
    
    if not inventario:
        print("\nEl inventario esta vacio.")
        return
    
    try:
        codigo = int(input("\nCodigo a buscar: "))
        articulo = buscar_articulo(inventario, codigo)
        
        if articulo:
            print("\n--- ARTICULO ENCONTRADO ---")
            mostrar_articulo(articulo)
        else:
            print("No se encontro el articulo.")
            
    except ValueError:
        print("Error: El codigo debe ser un numero.")

def modificar_stock_menu(inventario):
    # Modifica el stock de un articulo
    
    if not inventario:
        print("\nEl inventario esta vacio.")
        return inventario
    
    try:
        codigo = int(input("\nCodigo del articulo a modificar: "))
        articulo = buscar_articulo(inventario, codigo)
        
        if articulo:
            print(f"\nArticulo: {articulo['nombre']}")
            print(f"Stock actual: {articulo['stock']}")
            
            nuevo_stock = int(input("Nuevo stock: "))
            articulo["stock"] = nuevo_stock
            
            print("Stock modificado exitosamente.")
        else:
            print("Articulo no encontrado.")
            
    except ValueError:
        print("Error: Los valores deben ser numeros.")
    
    return inventario

def eliminar_articulo_menu(inventario):
    # Elimina un articulo
    
    if not inventario:
        print("\nEl inventario esta vacio.")
        return inventario
    
    try:
        codigo = int(input("\nCodigo del articulo a eliminar: "))
        articulo = buscar_articulo(inventario, codigo)
        
        if articulo:
            print(f"\nArticulo a eliminar: {articulo['nombre']}")
            confirmar = input("¿Confirmar eliminacion? (s/n): ").strip().lower()
            
            if confirmar == 's':
                inventario.remove(articulo)
                print("Articulo eliminado.")
            else:
                print("Operacion cancelada.")
        else:
            print("Articulo no encontrado.")
            
    except ValueError:
        print("Error: El codigo debe ser un numero.")
    
    return inventario

def mostrar_menu_principal():
    # Muestra el menu principal
    print("\n" + "="*40)
    print("      GESTION DE INVENTARIO")
    print("="*40)
    print("1. Agregar articulo")
    print("2. Buscar articulo")
    print("3. Modificar stock")
    print("4. Eliminar articulo")
    print("5. Mostrar inventario")
    print("6. Salir")
    print("-"*40)