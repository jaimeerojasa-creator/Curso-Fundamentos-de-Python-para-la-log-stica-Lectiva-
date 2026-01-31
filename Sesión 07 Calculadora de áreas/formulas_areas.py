# Archivo: formulas.py
import math  # Importamos esto para tener el valor exacto de PI

def calcular_area_triangulo(base, altura):
    area = (base * altura) / 2
    return area

def calcular_area_circulo(radio):
    # La formula es PI * radio al cuadrado
    area = math.pi * (radio ** 2)
    return area