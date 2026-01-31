# Ejercicio 2 Ingreso de notas con información.
nota1 = float(input("Ingresa la nota 1: "))
nota2 = float(input("Ingresa la nota 2: "))
nota3 = float(input("Ingresa la nota 3: "))

promedio = (nota1 + nota2 + nota3) / 3
print(f"Tu promedio es: {promedio:.2f}")

if promedio >= 5.0:
    print("Aprobado!") 
elif promedio >= 4.0:
    print("Va a examen") 
else:
    print("Reprobado")