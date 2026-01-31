# Caso > Conversión de temperatura

# --- De Celsius a Fahrenheit ---
# Fórmula: (C × 9/5) + 32 = F
temperatura_celsius = input("Ingresa la temperatura en °Celsius: ")
temperatura_celsius = float(temperatura_celsius)

temperatura_fahrenheit = round((temperatura_celsius * (9/5)) + 32, 2)

print(f"La temperatura en °Fahrenheit es: {temperatura_fahrenheit}")

print("-" * 30) # Esto crea una línea separadora visual

# --- De Fahrenheit a Celsius ---
# Fórmula: (F − 32) × 5/9 = C
temperatura_fahrenheit = input("Ingresa la temperatura en °Fahrenheit: ")
temperatura_fahrenheit = float(temperatura_fahrenheit)

temperatura_celsius = round((temperatura_fahrenheit - 32) * (5/9), 2)

print(f"La temperatura en °Celsius es: {temperatura_celsius}")