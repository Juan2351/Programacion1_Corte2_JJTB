#!/usr/bin/env python3
"""
ESTRUCTURAS DE CONTROL CONFUSAS - Versión Interactiva
Este código demuestra errores comunes y confusiones con estructuras de control en Python.
Los estudiantes pueden interactuar con cada ejemplo, predecir resultados y aprender activamente.
"""
import os
import time

def limpiar_pantalla():
    """Limpia la pantalla de la terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def esperar_enter(mensaje="Presiona Enter para continuar..."):
    """Espera a que el usuario presione Enter"""
    input(f"\n{mensaje}")

def mostrar_titulo(texto):
    """Muestra un título formateado"""
    print("\n" + "=" * 70)
    print(texto.center(70))
    print("=" * 70 + "\n")

def mostrar_seccion(texto):
    """Muestra un encabezado de sección"""
    print("\n" + "-" * 50)
    print(texto)
    print("-" * 50)

# Inicio del programa interactivo
limpiar_pantalla()
mostrar_titulo("ESTRUCTURAS DE CONTROL EN PYTHON - Sesión Interactiva")

print("¡Bienvenidos a la exploración interactiva de estructuras de control!")
print("Iremos descubriendo conceptos a través de ejemplos confusos.")
print("Participa activamente respondiendo a las preguntas y predicciones.")
esperar_enter()

# ===========================================================================
# Ejercicio 1: Modificación de una lista mientras se itera
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 1: MODIFICACIÓN DURANTE ITERACIÓN")

mostrar_seccion("📝 Analiza este código:")
print("""
numeros = [1, 2, 3, 4, 5]
print(f"Lista original: {numeros}")

# Intento de eliminar números pares durante la iteración
for numero in numeros:
    if numero % 2 == 0:  # Si es par
        numeros.remove(numero)

print(f"Lista después del bucle: {numeros}")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Qué resultado esperas después de ejecutar este código?") # La lista no estará vacía, será [1, 3, 5] o similar.
print("¿Crees que todos los números pares serán eliminados?") # No, no todos. El 4 se saltará.
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

# Ejecutar el código
numeros = [1, 2, 3, 4, 5]
print(f"\n✅ Lista original: {numeros}")

# Código problemático a propósito
for numero in numeros:
    if numero % 2 == 0:  # Si es par
        numeros.remove(numero)

print(f"Lista después del bucle: {numeros}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Coincidió con tu predicción?") # Depende del estudiante, pero el resultado real es [1, 3, 5] (el 4 se mantuvo)
print("¿Por qué no se eliminaron todos los números pares?") # Porque al eliminar un elemento (el 2), la lista se reajusta (el 3 pasa a la posición 1), y el índice del bucle avanza a la siguiente posición
print("¿Qué sucede cuando modificamos la lista mientras la recorremos?") # Se interrumpe la sincronía entre el índice del bucle y los elementos, causando que el bucle salte elementos o intente acceder a índices inexistentes. Es una mala práctica y debe evitarse
esperar_enter()

mostrar_seccion("🧪 EXPERIMENTO:")
print("Intenta este enfoque alternativo:")
print("""
numeros = [1, 2, 3, 4, 5]
numeros_filtrados = [num for num in numeros if num % 2 != 0]
# o también: numeros_filtrados = list(filter(lambda x: x % 2 != 0, numeros))
print(f"Lista filtrada: {numeros_filtrados}")
""")

# Demostración del enfoque correcto
numeros = [1, 2, 3, 4, 5]
numeros_filtrados = [num for num in numeros if num % 2 != 0]
print(f"\nResultado correcto: {numeros_filtrados}")

esperar_enter()

# ===========================================================================
# Ejercicio 2: Confusión con range()
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 2: CONFUSIÓN CON RANGE()")

mostrar_seccion("📝 Analiza este código:")
print("""
# Intento de imprimir números del 1 al 10
print("Usando range(10):")
for i in range(10):
    print(i, end=" ")

print("\\n\\nUsando range(1, 10):")
for i in range(1, 10):
    print(i, end=" ")      
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Qué números se imprimirán en cada caso?") # range(10): Imprimirá números del 0 al 9, range(1, 10): Imprimirá números del 1 al 9
print("¿Ambos bucles imprimirán del 1 al 10?") # Imprimir del 1 al 10: No, ninguno de los dos lo hará
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

# Ejecutar el código
print("\n✅ RESULTADO:")
print("Usando range(10):")
for i in range(10):
    print(i, end=" ")

print("\n\nUsando range(1, 10):")
for i in range(1, 10):
    print(i, end=" ")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Cuál es la diferencia entre range(10) y range(1, 10)?") # range(10) comienza en 0 (inicio implícito) y va hasta 9. range(1, 10) comienza en 1 y va hasta 9
print("¿Cómo funcionan los parámetros de range(inicio, fin, paso)?") # El parámetro 'fin' (stop) es EXCLUSIVO; la secuencia termina ANTES de alcanzar ese número. El 'inicio' (start) es INCLUSIVO, y el 'paso' (step) es opcional
print("¿Cómo obtendrías exactamente los números del 1 al 10?") # Usando range(1, 11), ya que el 11 es el límite exclusivo
esperar_enter()

print("\n✅ Para obtener exactamente del 1 al 10:")
for i in range(1, 11):  # El valor final no se incluye, por eso 11
    print(i, end=" ")
print()

esperar_enter()

# ===========================================================================
# Ejercicio 3: Bucle while infinito
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 3: BUCLE WHILE INFINITO")

mostrar_seccion("📝 Analiza este código:")
print("""
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    # Olvidamos incrementar el contador
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Qué pasará cuando se ejecute este código?") # ¿Qué pasará?: El bucle nunca terminará (se dice que es un bucle infinito)
print("¿El bucle terminará en algún momento?") # ¿Terminará?: No. El valor de contador siempre será 1, por lo que la condición contador <= 5 siempre será True
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
print("Este código crearía un bucle infinito porque el contador nunca cambia.")
print("Por seguridad, no lo ejecutaremos realmente.")
print("El código correcto debería incluir: contador += 1")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Por qué es importante actualizar la condición de un bucle while?") # Para asegurar que, en algún momento, la condición booleana se vuelva False y el bucle pueda terminar, evitando un bloqueo del programa
print("¿Qué diferencias hay entre bucles for y while?") # 'for' se usa cuando se conoce el número de iteraciones (o sobre una colección finita). 'while' se usa cuando el número de iteraciones es desconocido y depende de una condición lógica (ej. esperar la entrada de un usuario)
print("¿En qué situaciones es preferible usar un bucle while en lugar de for?") # Cuando se necesita repetir código hasta que una condición externa (no basada en un índice o longitud) cambie (ej. manejo de menús, bucles de juego, o lectura de un stream de datos)
esperar_enter()

mostrar_seccion("🧪 EXPERIMENTO:")
print("Veamos la versión corregida:")
print("""
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1  # No olvidamos incrementar el contador
""")

# Ejecutar código corregido
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1  # Incrementamos correctamente

esperar_enter()

# ===========================================================================
# Ejercicio 4: Confusión con break vs. continue
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 4: BREAK VS. CONTINUE")

mostrar_seccion("📝 Analiza estos dos códigos:")
print("""
print("Código 1 (usando break):")
for i in range(1, 10):
    if i == 5:
        print(f"Encontré el {i}. Saliendo del bucle.")
        break
    print(f"Procesando número {i}")

print("\\nCódigo 2 (usando continue):")
for i in range(1, 10):
    if i == 5:
        print(f"Encontré el {i}. Saltando a la siguiente iteración.")
        continue
    print(f"Procesando número {i}")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Cuál será la diferencia en la salida de ambos códigos?") # Código 1 (break): Procesará los números 1, 2, 3, 4. Al llegar a 5, saldrá y no procesará más números
print("¿Qué números se procesarán en cada caso?") # Código 2 (continue): Procesará los números 1, 2, 3, 4, 6, 7, 8, 9. Al llegar a 5, saltará la línea de print e irá directamente a la siguiente iteración (6)
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
print("Código 1 (usando break):")
for i in range(1, 10):
    if i == 5:
        print(f"Encontré el {i}. Saliendo del bucle.")
        break
    print(f"Procesando número {i}")

print("\nCódigo 2 (usando continue):")
for i in range(1, 10):
    if i == 5:
        print(f"Encontré el {i}. Saltando a la siguiente iteración.")
        continue
    print(f"Procesando número {i}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Qué diferencia hay entre break y continue?") # 'break' TERMINA el bucle por completo y salta al código después del bucle. 'continue' DETIENE la iteración actual y salta al inicio de la siguiente iteración del bucle
print("¿En qué situaciones usarías cada uno?") # 'break' se usa cuando encuentras lo que buscas y no necesitas seguir. 'continue' se usa cuando quieres omitir el procesamiento de un elemento específico, pero seguir con los demás
print("¿Qué sucede con el código después del bucle en ambos casos?") # En ambos casos, el código después del bucle SÍ se ejecuta una vez que el bucle termina (ya sea por break o por finalización normal)
esperar_enter()

# ===========================================================================
# Ejercicio 5: Bucles anidados y confusión con break
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 5: BUCLES ANIDADOS Y BREAK")

mostrar_seccion("📝 Analiza este código:")
print("""
print("Buscando combinación en matriz:")
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

objetivo = 6
encontrado = False

for fila in matriz:
    for elemento in fila:
        print(f"Verificando: {elemento}")
        if elemento == objetivo:
            print(f"¡Encontrado {objetivo}!")
            encontrado = True
            break  # ¿Este break sale de ambos bucles?
    
    print("Fin de la fila")

print(f"Búsqueda terminada. Encontrado: {encontrado}")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿El break interno saldrá de ambos bucles o solo del bucle interno?") # break: Solo saldrá del bucle interno (for elemento in fila)
print("¿Cuántas filas se procesarán?") # Filas procesadas: Se procesarán las filas [1, 2, 3], [4, 5, 6], y [7, 8, 9] (las tres), ya que el break interno permite que el bucle externo (for fila in matriz) continúe
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

objetivo = 6
encontrado = False

for fila in matriz:
    for elemento in fila:
        print(f"Verificando: {elemento}")
        if elemento == objetivo:
            print(f"¡Encontrado {objetivo}!")
            encontrado = True
            break  # Solo sale del bucle interno
    
    print("Fin de la fila")

print(f"Búsqueda terminada. Encontrado: {encontrado}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿El break solo afecta al bucle más cercano donde se encuentra?") # SÍ. 'break' en Python siempre afecta solo al bucle inmediatamente envolvente
print("¿Cómo podrías salir de ambos bucles a la vez en Python?") # La forma más común es usar una bandera booleana ('encontrado' en este caso) que se verifica en el bucle externo. Otra forma es encapsular los bucles en una función y usar 'return'
print("¿Qué estrategias hay para controlar bucles anidados?") # 1. Usar una bandera (flag). 2. Usar una función y 'return'. 3. Usar el bloque else del bucle for (es más avanzado y menos común)
esperar_enter()

mostrar_seccion("🧪 EXPERIMENTO:")
print("Una forma de salir de ambos bucles:")
print("""
encontrado = False
for fila in matriz:
    for elemento in fila:
        if elemento == objetivo:
            encontrado = True
            break
    if encontrado:  # Si encontramos el elemento, también salimos del bucle externo
        break
""")

esperar_enter()

# ===========================================================================
# Ejercicio 6: Comprensiones de lista vs bucles tradicionales
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 6: COMPRENSIONES VS. BUCLES TRADICIONALES")

mostrar_seccion("📝 Analiza estos dos códigos:")
print("""
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Método 1: Bucle tradicional")
pares = []
for num in numeros:
    if num % 2 == 0:
        pares.append(num ** 2)
print(f"Cuadrados de números pares: {pares}")

print("\\nMétodo 2: Comprensión de lista")
pares = [num ** 2 for num in numeros if num % 2 == 0]
print(f"Cuadrados de números pares: {pares}")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Ambos métodos producirán el mismo resultado?") # Resultado: Ambos métodos producirán el mismo resultado ([4, 16, 36, 64, 100])
print("¿Cuáles son las ventajas y desventajas de cada enfoque?") #Ventajas/Desventajas: La comprensión es más concisa pero menos flexible. El bucle es más flexible pero más verboso
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Método 1: Bucle tradicional")
pares = []
for num in numeros:
    if num % 2 == 0:
        pares.append(num ** 2)
print(f"Cuadrados de números pares: {pares}")

print("\nMétodo 2: Comprensión de lista")
pares = [num ** 2 for num in numeros if num % 2 == 0]
print(f"Cuadrados de números pares: {pares}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Cuándo es preferible usar comprensiones de listas?") # Cuando el objetivo es simple: crear una nueva lista basada en la transformación y/o filtrado de una colección existente. (Es más rápido y 'pythónico')
print("¿Cuándo es mejor usar bucles tradicionales?") # Cuando la lógica es compleja (requiere múltiples operaciones, 'break'/'continue', o la creación de estructuras de datos complejas), o cuando se necesita modificar una variable externa
print("¿Cómo afecta cada enfoque a la legibilidad del código?") # La comprensión de lista es excelente para la legibilidad si el código cabe en una línea. El bucle tradicional es mejor si la expresión requiere varias líneas o anidamiento profundo
esperar_enter()

# ===========================================================================
# Cierre
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("CONCLUSIÓN DE LA EXPLORACIÓN INTERACTIVA")

print("""
Hemos explorado conceptos confusos sobre estructuras de control en Python:

1. Modificación de colecciones durante la iteración
2. Funcionamiento y parámetros de range()
3. Bucles infinitos y actualización de condiciones
4. Diferencias entre break y continue
5. Comportamiento de break en bucles anidados
6. Comprensiones de lista vs. bucles tradicionales

A continuación, trabajaremos con los ejercicios prácticos para
aplicar estos conceptos de forma correcta y elegante.
""")

esperar_enter("Presiona Enter para finalizar...")

limpiar_pantalla()
print("¡Gracias por participar en la exploración de estructuras de control!")
print("Continúa con los ejercicios prácticos.")