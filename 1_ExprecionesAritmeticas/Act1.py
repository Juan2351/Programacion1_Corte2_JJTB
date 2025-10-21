"""
EXPRESIONES ARITMÉTICAS CONFUSAS - Actividad 1
Este código demuestra errores comunes y confusión con expresiones aritméticas.
Los estudiantes deben identificar los problemas y entender la precedencia de operadores.
"""

print("=" * 60)
print("EXPRESIONES ARITMÉTICAS - Errores Comunes")
print("=" * 60)
print()

# Problema 1: No entender la precedencia de operadores
print("Problema 1: Confusión con Precedencia de Operadores")
print("-" * 40)

# ¿Qué calcula esto?
result1 = 5 + 3 * 2
print(f"5 + 3 * 2 = {result1}")
print("¿Es (5 + 3) * 2 = 16?") # Si, esto se debe a que el orden de solucion es primero parentesis y despues multiplicacion
print("¿O es 5 + (3 * 2) = 11?") # Misma explicacion de arriba
print()

# Otro ejemplo confuso
result2 = 10 - 2 + 3
print(f"10 - 2 + 3 = {result2}")
print("¿Es 10 - (2 + 3) = 5?") # Si, esto debido al menos fuera del parentesis, este cambia los signos
print("¿O es (10 - 2) + 3 = 11?") # Misma explicacion de la parte de arriba
print()

# Problema 2: Confusión con división
print("Problema 2: Tipos de División")
print("-" * 40)

result3 = 7 / 2
result4 = 7 // 2
result5 = 7 % 2

print(f"7 / 2 = {result3}   (¿Qué tipo de división?)")
print(f"7 // 2 = {result4}  (¿Qué significa //?)") # Division entera, la de toda la vida
print(f"7 % 2 = {result5}   (¿Qué es %?)") # Operador de modulo, un ejemplo de uso es para saber si un numero es par
print()

# Problema 3: Confusión con operador de potencia
print("Problema 3: Operador de Potencia")
print("-" * 40)

result6 = 2 ** 3 
result7 = 2 * 3
result8 = 2 ^ 3  # ¡Esto NO es potencia!

print(f"2 ** 3 = {result6}  (¿Es esto potencia?)") # Si, es la forma correcta
print(f"2 * 3 = {result7}   (¿Es esto potencia?)") # No, es un producto de toda la vida
print(f"2 ^ 3 = {result8}   (¿Es esto potencia?)") # No, no es potencia
print("¡Advertencia: ^ NO es potencia en Python!")
print()

# Problema 4: Expresión compleja sin paréntesis
print("Problema 4: Expresión Compleja")
print("-" * 40)

result9 = 2 + 3 * 4 - 5 / 2
print(f"2 + 3 * 4 - 5 / 2 = {result9}")
print("¿Cómo se evalúa esto?") # Se llega al resultado por medio del orden de operaciones
print("¿En qué orden ocurren las operaciones?") # Se  hacen la * y la / de izquierda a derecha, despues se hace el resto
print()

# Problema 5: Confusión con mezcla de tipos
print("Problema 5: Mezcla de Tipos")
print("-" * 40)

result10 = 5 + 3.0
result11 = 10 / 2
result12 = 10 // 2

print(f"5 + 3.0 = {result10}  (tipo: {type(result10).__name__})")
print(f"10 / 2 = {result11}   (tipo: {type(result11).__name__})")
print(f"10 // 2 = {result12}  (tipo: {type(result12).__name__})")
print("¿Por qué los tipos son diferentes?") # Los tipos son diferentes debido a que en 1 hay una + entre un int y un float, por ende da float
print() # En 2 hay una / y eesto siempre va a dar un float por su naturaleza , en 3 hay // y este siempre nos devuelve un int

# Problema 6: Números negativos y operadores
print("Problema 6: Números Negativos")
print("-" * 40)

result13 = -5 + 3
result14 = 5 + -3
result15 = 5 - -3
result16 = -5 * -3

print(f"-5 + 3 = {result13}")
print(f"5 + -3 = {result14}")
print(f"5 - -3 = {result15}  (¿Por qué es 8?)") # Por el producto de signos
print(f"-5 * -3 = {result16}")
print()

# Problema 7: Los paréntesis hacen la diferencia
print("Problema 7: Impacto de Paréntesis")
print("-" * 40)

result17 = 2 + 3 * 4 
result18 = (2 + 3) * 4
result19 = 2 + (3 * 4)

print(f"2 + 3 * 4 = {result17}")
print(f"(2 + 3) * 4 = {result18}")
print(f"2 + (3 * 4) = {result19}")
print("¡Mismos números, resultados diferentes!") # Dan esos resultados porque siempre se resuelve primero el parentesis y despues lo demas
print()

# Problema 8: Múltiples divisiones
print("Problema 8: Múltiples Divisiones")
print("-" * 40)

result20 = 20 / 4 / 2
result21 = 20 / (4 / 2)
result22 = (20 / 4) / 2

print(f"20 / 4 / 2 = {result20}") # De izquierda a derecha
print(f"20 / (4 / 2) = {result21}") # Primero parentesis y despues lo otro
print(f"(20 / 4) / 2 = {result22}") # Primero parentesis y despues lo otro
print("¿De qué manera se evalúa?")
print()

# Problema 9: Confusión con operador módulo
print("Problema 9: Operador Módulo")
print("-" * 40)

result23 = 17 % 5
result24 = 17 / 5
result25 = 17 // 5

print(f"17 % 5 = {result23}   (¿Qué significa esto?)") # El residuo es 2
print(f"17 / 5 = {result24}") # Float por /
print(f"17 // 5 = {result25}") # int por //
print("¿Cómo se relacionan?") # Todos dividen pero sirven para cosas diferentes
print()

# Problema 10: Cálculo del mundo real que sale mal
print("Problema 10: Ejemplo del Mundo Real")
print("-" * 40)

# Calcular: (100 + 50) * 0.15 impuesto
wrong_tax = 100 + 50 * 0.15
correct_tax = (100 + 50) * 0.15

print("Calculando impuesto del 15% sobre $150:")
print(f"100 + 50 * 0.15 = ${wrong_tax}")
print(f"(100 + 50) * 0.15 = ${correct_tax}") # Este es el correcto porque en el otro solo esta aplicando el 15% al 50, no a todo
print("¿Cuál es correcto?")
print()

# Problema 11: Confusión con conversión de temperatura
print("Problema 11: Conversión de Temperatura")
print("-" * 40)

celsius = 25
# Convertir a Fahrenheit: F = C * 9/5 + 32
wrong_fahrenheit = celsius * 9 / 5 + 32
also_wrong = celsius * 9 / (5 + 32)
correct_fahrenheit = (celsius * 9 / 5) + 32

print(f"25°C a Fahrenheit:")
print(f"celsius * 9 / 5 + 32 = {wrong_fahrenheit}")
print(f"celsius * 9 / (5 + 32) = {also_wrong}")
print(f"(celsius * 9 / 5) + 32 = {correct_fahrenheit}")
print("¿Qué fórmula es correcta?") # La 1 y la 3 son correctas porque el parentesis no afecta en este caso, se hace de igual manera de izquierda a derecha
print()

# Problema 12: Cálculo de promedio
print("Problema 12: Cálculo de Promedio")
print("-" * 40)

a, b, c = 10, 20, 30
wrong_average = a + b + c / 3
correct_average = (a + b + c) / 3

print(f"Promedio de 10, 20, 30:")
print(f"a + b + c / 3 = {wrong_average}")
print(f"(a + b + c) / 3 = {correct_average}")
print("¿Por qué son diferentes?") # Son diferentes por el uso de parentesis, en el que no tiene solo esta dividiendo entre 3 al valor de c
print()

print("=" * 60)
print("¿Puedes identificar todos los problemas?") # Si, aunque en el 11 decia que el 1 era incorrecto no me parece que lo fuese
print("¿Entiendes por qué cada resultado es lo que es?") # Si
print("=" * 60)