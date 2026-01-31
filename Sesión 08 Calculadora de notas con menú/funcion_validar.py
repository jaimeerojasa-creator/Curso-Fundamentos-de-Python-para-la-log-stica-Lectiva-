# --- Función Auxiliar ---
# Esta función se encarga validar que se ingresa una nota válida.
# Recibe el número de nota (1, 2, 3...) solo para mostrarlo en el mensaje.
def pedir_nota_validada(numero_indice):
    while True:
        try:
            nota = float(input(f"Ingrese la nota {numero_indice}: "))
            if 1.0 <= nota <= 7.0:
                return nota # Si está buena, la devolvemos y rompemos el ciclo
            else:
                print("Error: La nota debe estar entre 1.0 y 7.0")
        except ValueError:
            print("Error: Debe ingresar un número.")