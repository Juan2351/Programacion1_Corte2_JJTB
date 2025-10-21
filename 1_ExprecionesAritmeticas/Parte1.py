"""
🟢 NIVEL 1: Básico (Operadores Fundamentales)


Ejercicio 1.1: Predice los Resultados
# Evalúa sin ejecutar:
print(True and False)
print(True or False)
print(not True)
print(not False)
Tu predicción: False - True - False - True
Resultado real: False - True - False - True
Explicación: Aplicación directa de las tablas de verdad para operadores lógicos. </details>


Ejercicio 1.2: Operadores Combinados
a, b, c = True, False, True
print(a and b)  # ?
print(a or b)   # ?
print(b or c)   # ?
print(a and c)  # ?
Tus predicciones: False, True, True, True
Resultado: False, True, True, True
Explicación: - True and False = False - True or False = True - False or True = True - True and True = True </details>


Ejercicio 1.3: Precedencia
a, b, c = True, False, True
print(a and b or c)      # ?
print(a or b and c)      # ?
print(not a or b)        # ?
print(not (a or b))      # ?
Tus predicciones: True, True, False, False
Resultado: True, True, False, False
Explicación: - a and b or c = (True and False) or True = False or True = True - a or b and c = True or (False and True) = True or False = True - not a or b = not True or False = False or False = False - not (a or b) = not (True or False) = not True = False </details>


Ejercicio 1.4: Comparaciones y Lógica
x = 5
print(x > 3 and x < 10)  # ?
print(x < 3 or x > 10)   # ?
print(not x > 3)         # ?
Tus predicciones: True, False, False
Resultado:
True, False, False
Explicación: - x > 3 and x < 10 = 5 > 3 and 5 < 10 = True and True = True - x < 3 or x > 10 = 5 < 3 or 5 > 10 = False or False = False - not x > 3 = not (5 > 3) = not True = False </details>


Ejercicio 1.5: Comparaciones Encadenadas
x = 5
print(3 < x < 10)        # ?
print(1 <= x <= 3)       # ?
print(10 > x > 3)        # ?
Tus predicciones: True, False, True
Resultado:
True, False, True
Explicación: - 3 < x < 10 = 3 < 5 < 10 = True and True = True - 1 <= x <= 3 = 1 <= 5 <= 3 = True and False = False - 10 > x > 3 = 10 > 5 > 3 = True and True = True </details>
"""