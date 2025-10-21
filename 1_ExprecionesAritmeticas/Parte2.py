"""
🟡 NIVEL 2: Intermedio (Valores y Cortocircuito)


Ejercicio 2.1: Valores Retornados
print("hola" and "mundo")  # ?
print("hola" and "")       # ?
print("" and "mundo")      # ?
print("hola" or "mundo")   # ?
print("" or "mundo")       # ?
Tus predicciones: "mundo", "", "", "hola", "mundo"
Resultado:
"mundo", "", "", "hola", "mundo"
Explicación: - and retorna el primer valor falsy o el último valor - or retorna el primer valor truthy o el último valor - "" es falsy, "hola" y "mundo" son truthy </details>


Ejercicio 2.2: Truthy y Falsy
print(bool(0))          # ?
print(bool(""))         # ?
print(bool([]))         # ?
print(bool([0]))        # ?
print(bool(" "))        # ?
print(bool(None))       # ?
Tus predicciones: False, False, False, True, True, False
Resultado:
False, False, False, True, True, False
Explicación: - 0, "", [], None son valores falsy (evalúan a False) - [0] (lista con elementos) y " " (cadena no vacía) son truthy </details>


Ejercicio 2.3: Evaluación de Cortocircuito
Evalúa qué se imprime:
def f1():
    print("f1 ejecutada")
    return True
def f2():
    print("f2 ejecutada")
    return False
# Caso 1
print("Caso 1:")
resultado = f1() and f2()
print(f"Resultado: {resultado}")
# Caso 2
print("\nCaso 2:")
resultado = f2() and f1()
print(f"Resultado: {resultado}")
# Caso 3
print("\nCaso 3:")
resultado = f1() or f2()
print(f"Resultado: {resultado}")
Tu predicción: _______
<details> <summary>Ver Solución</summary>
Resultado:
Caso 1:
f1 ejecutada
f2 ejecutada
Resultado: False
Caso 2:
f2 ejecutada
Resultado: False
Caso 3:
f1 ejecutada
Resultado: True
Explicación: - Caso 1: f1() es True, por lo que debe evaluar f2() también - Caso 2: f2() es False, así que no evalúa f1() (cortocircuito) - Caso 3: f1() es True, así que no evalúa f2() (cortocircuito) </details>

Funciones f1() retorna True, f2() retorna False.
Caso 1: f1() and f2() → se ejecutan ambas, resultado True.
Caso 2: f2() and f1() → solo se ejecuta f2(), resultado False.
Caso 3: f1() or f2() → solo se ejecuta f1(), resultado True.



Ejercicio 2.4: Operadores de Pertenencia
nums = [1, 2, 3, 4, 5]
print(3 in nums)        # ?
print(6 in nums)        # ?
print(6 not in nums)    # ?
word = "Python"
print("P" in word)      # ?
print("p" in word)      # ?
print("th" in word)     # ?
Tus predicciones: True, False, True, True, False, True
Resultado:
True, False, True, True, False, True
Explicación: - in comprueba si el elemento está en la colección - not in comprueba si el elemento no está en la colección - Las comparaciones en cadenas son sensibles a mayúsculas/minúsculas - Subcadenas también funcionan con in </details>


Ejercicio 2.5: Identidad vs Igualdad
lista1 = [1, 2, 3]
lista2 = [1, 2, 3]
lista3 = lista1
print(lista1 == lista2)  # ?
print(lista1 is lista2)  # ?
print(lista1 == lista3)  # ?
print(lista1 is lista3)  # ?
Tus predicciones: True, False, True, True
Resultado:
True, False, True, True
Explicación: - == compara el contenido (valor) - is compara la identidad (referencia en memoria) - lista1 y lista2 tienen el mismo contenido pero son objetos diferentes - lista1 y lista3 son el mismo objeto (misma referencia) </details>
"""