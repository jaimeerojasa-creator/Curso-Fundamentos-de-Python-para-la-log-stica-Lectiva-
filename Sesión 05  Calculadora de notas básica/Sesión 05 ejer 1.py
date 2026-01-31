# Ejercicio 1 Ingreso de notas
nota1 = float(input("Ingresa la nota 1: "))
nota2 = float(input("Ingresa la nota 2: "))
nota3 = float(input("Ingresa la nota 3: "))

promedio = (nota1 + nota2 + nota3) / 3
print("Tu promedio es:", round(promedio, 2))

if promedio >= 4.0:
    print("Aprobado!")
else:
    print("Reprobado")