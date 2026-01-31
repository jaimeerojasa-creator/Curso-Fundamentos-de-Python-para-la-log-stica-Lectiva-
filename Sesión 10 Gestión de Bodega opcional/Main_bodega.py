# ============================================
# PROGRAMA PRINCIPAL
# ============================================
import Funciones_bodega as fb

def main():
    # Programa principal
    
    print("\n" + "="*50)
    print("   SISTEMA DE GESTION DE BODEGA")
    print("   (Datos guardados en 'inventario.txt')")
    print("="*50)
    
    # CARGAR DATOS AL INICIAR
    print("\nCargando inventario...")
    inventario = fb.cargar_desde_archivo()
    
    # MENU PRINCIPAL
    while True:
        fb.mostrar_menu_principal()
        
        opcion = input("\nSeleccione opcion (1-6): ").strip()
        
        if opcion == "1":
            inventario = fb.agregar_nuevo_articulo(inventario)
            
        elif opcion == "2":
            fb.buscar_articulo_menu(inventario)
            
        elif opcion == "3":
            inventario = fb.modificar_stock_menu(inventario)
            
        elif opcion == "4":
            inventario = fb.eliminar_articulo_menu(inventario)
            
        elif opcion == "5":
            fb.mostrar_inventario(inventario)
            
        elif opcion == "6":
            # GUARDAR DATOS AL SALIR
            print("\nGuardando inventario...")
            fb.guardar_en_archivo(inventario)
            
            print("\n" + "="*50)
            print("   Programa terminado")
            print("   Los datos han sido guardados")
            print("="*50)
            break
            
        else:
            print("\nOpcion no valida. Intente de nuevo.")

# Punto de entrada
if __name__ == "__main__":
    main()