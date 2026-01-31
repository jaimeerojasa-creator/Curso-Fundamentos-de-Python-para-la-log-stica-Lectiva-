# MODULO QUE USA DICCIONARIOS PARA ARTICULOS

def crear_articulo(codigo, nombre, stock, unidad):
    # Crea y retorna un diccionario representando un articulo
    articulo = {"codigo": codigo, "nombre": nombre, "stock": stock, "unidad": unidad}
    return articulo

def buscar_articulo_por_codigo(inventario, codigo_buscar):
    # Busca en la lista de diccionarios por codigo
    for diccionario_articulo in inventario:
        if diccionario_articulo["codigo"] == codigo_buscar:
            return diccionario_articulo
    return None

def mostrar_info_articulo(diccionario_articulo):
    # Muestra la informacion de un diccionario-articulo
    print("\n--- INFORMACION DEL ARTICULO ---")
    print(f"Codigo: {diccionario_articulo['codigo']}")
    print(f"Nombre: {diccionario_articulo['nombre']}")
    print(f"Stock:  {diccionario_articulo['stock']}")
    print(f"Unidad: {diccionario_articulo['unidad']}")

def modificar_stock_articulo(diccionario_articulo, nuevo_stock):
    # Modifica el stock en el diccionario del articulo
    diccionario_articulo["stock"] = nuevo_stock
    return diccionario_articulo

def eliminar_articulo_lista(inventario, diccionario_articulo):
    # Elimina un diccionario-articulo de la lista
    inventario.remove(diccionario_articulo)
    return inventario

def mostrar_inventario_completo(inventario):
    # Muestra todos los diccionarios-articulos en la lista
    if not inventario:
        print("\nEl inventario esta vacio.")
        return
    
    print("\n" + "="*60)
    print("           INVENTARIO (Lista de Diccionarios)")
    print("="*60)
    print(f"{'CODIGO':<10} {'NOMBRE':<20} {'STOCK':<10} {'UNIDAD':<15}")
    print("-"*60)
    
    # Ordenar los diccionarios por codigo
    inventario_ordenado = sorted(inventario, key=lambda d: d["codigo"])
    
    for articulo_dict in inventario_ordenado:
        print(f"{articulo_dict['codigo']:<10} " f"{articulo_dict['nombre']:<20} " f"{articulo_dict['stock']:<10} " f"{articulo_dict['unidad']:<15}")
    print(f"\nTotal de articulos en inventario: {len(inventario)}")
    print("(Cada articulo es un diccionario con 4 pares clave-valor)")

def validar_codigo_unico(inventario, codigo):
    # Valida que no exista otro diccionario con el mismo codigo
    for articulo_dict in inventario:
        if articulo_dict["codigo"] == codigo:
            return False
    return True