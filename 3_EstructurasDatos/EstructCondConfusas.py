#!/usr/bin/env python3
"""
ESTRUCTURAS CONDICIONALES CONFUSAS - Versión Interactiva
Este código demuestra errores comunes y confusiones con estructuras condicionales en Python.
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
mostrar_titulo("ESTRUCTURAS CONDICIONALES EN PYTHON - Sesión Interactiva")

print("¡Bienvenidos a la exploración interactiva de estructuras condicionales!")
print("Iremos descubriendo conceptos a través de ejemplos confusos.")
print("Participa activamente respondiendo a las preguntas y predicciones.")
esperar_enter()

# ===========================================================================
# Ejercicio 1: Confusión con indentación
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 1: INDENTACIÓN EN CONDICIONALES")

mostrar_seccion("📝 Analiza este código:")
print("""
edad = 17
if edad < 18:
    print("Eres menor de edad")
    print("No puedes entrar")
print("Verificación completada")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("Discute con tu compañero: ¿Qué líneas se ejecutarán si edad = 17?")
print("Escribe tu predicción en tu cuaderno.")
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

# Ejecutar el código
edad = 17
print("\n✅ RESULTADO REAL:")
if edad < 18:
    print("Eres menor de edad")
    print("No puedes entrar")
print("Verificación completada")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Coincidió con tu predicción?") # Si, pensamos que deberia de pasar justo eso
print("¿Qué líneas forman parte del bloque if y cuáles no?") 
print("¿Qué determina si una línea es parte del bloque if?")
esperar_enter()
# Las lineas que pertenecen a if son las que estan con sangria y la del if, las que no son las que no cumplen con eso

mostrar_seccion("🧪 EXPERIMENTO:")
print("Ahora probemos con edad = 19")
esperar_enter("Presiona Enter para ejecutar con edad = 19...")

edad = 19
print("\n✅ RESULTADO CON edad = 19:")
if edad < 18:
    print("Eres menor de edad")
    print("No puedes entrar")
print("Verificación completada")

esperar_enter()

# ===========================================================================
# Ejercicio 2: Confusión con operador de asignación vs. comparación
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 2: ASIGNACIÓN VS COMPARACIÓN")

mostrar_seccion("📝 Analiza este código:")
print("""
x = 5
if x = 10:
    print("x es igual a 10")
else:
    print("x no es igual a 10")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Este código funcionará? ¿Qué resultado tendría?") # No deberia, para que funcione tendriamos que poner otro igual en la condicion
print("Discute con tu compañero antes de ejecutarlo.")
esperar_enter("Cuando tengas tu predicción, presiona Enter para intentar ejecutar...")

print("\n✅ RESULTADO:")
try:
    x = 5
    # La siguiente línea tiene un error a propósito
    # if x = 10:
    #     print("x es igual a 10")
    # else:
    #     print("x no es igual a 10")
    print("SyntaxError: invalid syntax")
    print("Python no permite usar '=' (asignación) en una condición.")
    print("El operador de comparación correcto es '==' (igualdad).")
except Exception as e:
    print(f"Error: {e}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Cuál es la diferencia entre = y == en Python?") # Su uso, el = es para asignar un valor a una llave, mientras que == es para decir que es igual
print("¿Qué pasaría si corrigiéramos el código usando == en lugar de =?") # se solucionaria el error
esperar_enter("Presiona Enter para ver el código corregido...")

print("\n✅ CÓDIGO CORREGIDO:")
x = 5
if x == 10:
    print("x es igual a 10")
else:
    print("x no es igual a 10")

esperar_enter()

# ===========================================================================
# Ejercicio 3: Confusión con valores como condiciones
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 3: VALORES COMO CONDICIONES")

mostrar_seccion("📝 Analiza este código:")
print("""
valores = [0, 1, "", "texto", [], [1, 2], None, True, False]

for valor in valores:
    if valor:
        print(f"{valor} se evalúa como True")
    else:
        print(f"{valor} se evalúa como False")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Puedes identificar un patrón sobre qué valores se consideran True/False?") # SÍ, el patrón se basa en si el valor representa 'cero' o 'vacío' (Falsy) o si contiene algo (Truthy)
print("¿Qué tienen en común los valores que se evalúan como False?")         # Todos representan alguna forma de cero numérico (0, 0.0), vacío ("" o [] o {}), o la ausencia de valor (None)
esperar_enter("Cuando tengas tus predicciones, presiona Enter para ver los resultados...")

print("\n✅ RESULTADO REAL:")
valores = [0, 1, "", "texto", [], [1, 2], None, True, False]

for valor in valores:
    if valor:
        print(f"{repr(valor)} se evalúa como True")
    else:
        print(f"{repr(valor)} se evalúa como False")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Puedes identificar un patrón sobre qué valores se consideran True/False?") # SÍ, el patrón es la 'vacuidad' o 'ausencia de valor'
print("¿Qué tienen en común los valores que se evalúan como False?")         # Todos representan alguna forma de cero, vacío o ausencia
esperar_enter()

# ===========================================================================
# Ejercicio 4: Confusión con múltiples condiciones anidadas
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 4: ANIDACIÓN DE CONDICIONALES")

mostrar_seccion("📝 Analiza este código confuso:")
print("""
edad = 16
tiene_permiso = True

if edad < 18:
    if tiene_permiso:
        print("Es menor de edad pero tiene permiso")
    else:
        print("Es menor de edad y no tiene permiso")
else:
    print("Es mayor de edad")
    if not tiene_permiso:
        print("Pero no tiene permiso")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("Con edad = 16 y tiene_permiso = True, ¿qué mensajes se mostrarán?") # "Es menor de edad pero tiene permiso"
print("¿Y si cambiamos tiene_permiso a False?")
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO CON edad = 16, tiene_permiso = True:")
edad = 16
tiene_permiso = True

if edad < 18:
    if tiene_permiso:
        print("Es menor de edad pero tiene permiso")
    else:
        print("Es menor de edad y no tiene permiso")
else:
    print("Es mayor de edad")
    if not tiene_permiso:
        print("Pero no tiene permiso")

mostrar_seccion("Ahora probemos con tiene_permiso = False")
esperar_enter("Presiona Enter para ejecutar con tiene_permiso = False...")

print("\n✅ RESULTADO CON edad = 16, tiene_permiso = False:")
edad = 16
tiene_permiso = False

if edad < 18:
    if tiene_permiso:
        print("Es menor de edad pero tiene permiso")
    else:
        print("Es menor de edad y no tiene permiso")
else:
    print("Es mayor de edad")
    if not tiene_permiso:
        print("Pero no tiene permiso")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Cómo podríamos simplificar este código usando operadores lógicos (and/or)?") 
# Usando 'and' y 'elif' para cubrir las combinaciones principales de edad y permiso en una estructura plana (sin anidación)
esperar_enter("Presiona Enter para ver una versión simplificada...")

print("\n✅ VERSIÓN SIMPLIFICADA:")
if edad < 18 and tiene_permiso:
    print("Es menor de edad pero tiene permiso")
elif edad < 18:
    print("Es menor de edad y no tiene permiso")
elif not tiene_permiso:
    print("Es mayor de edad pero no tiene permiso")
else:
    print("Es mayor de edad y tiene permiso")

esperar_enter()

# ===========================================================================
# Ejercicio 5: Confusión con el orden de condiciones
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 5: ORDEN DE CONDICIONES")

mostrar_seccion("📝 Analiza este código confuso:")
print("""
nota = 85

if nota >= 60:
    print("Aprobado")
elif nota >= 90:
    print("Sobresaliente")
elif nota >= 70:
    print("Notable")
else:
    print("Suspenso")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("Con nota = 85, ¿qué mensaje se mostrará?") # "Notable"
print("¿Y con nota = 95?") # "Sobresaliente"
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO CON nota = 85:")
nota = 85

if nota >= 60:
    print("Aprobado")
elif nota >= 90:
    print("Sobresaliente")
elif nota >= 70:
    print("Notable")
else:
    print("Suspenso")

mostrar_seccion("Ahora probemos con nota = 95")
esperar_enter("Presiona Enter para ejecutar con nota = 95...")

print("\n✅ RESULTADO CON nota = 95:")
nota = 95

if nota >= 60:
    print("Aprobado")
elif nota >= 90:
    print("Sobresaliente")
elif nota >= 70:
    print("Notable")
else:
    print("Suspenso")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Por qué no se muestra 'Sobresaliente' incluso cuando la nota es 95?") 
# Porque la primera condición (nota >= 60) es True, y en una estructura if-elif-else, solo se ejecuta el primer bloque cuya condición es True
print("¿Cómo influye el orden de las condiciones en el resultado?")
# El orden es CRÍTICO: las condiciones deben ir de MAYOR ESPECIFICIDAD/RESTRICCIÓN a MENOR (de 90+ a 60+). Si las condiciones más amplias van primero, "capturan" los casos que deberían ir a condiciones más específicas
esperar_enter("Presiona Enter para ver el código corregido...")

print("\n✅ CÓDIGO CORREGIDO:")
if nota >= 90:
    print("Sobresaliente")
elif nota >= 70:
    print("Notable")
elif nota >= 60:
    print("Aprobado")
else:
    print("Suspenso")

mostrar_seccion("🧪 MINI DESAFÍO:")
print("Modifica este código para verificar tres rangos de edad:")
print("- Niños: 0-12 años")
print("- Adolescentes: 13-17 años")
print("- Adultos: 18 o más años")
print("\nPuedes trabajar en el archivo 01_if_simple.py de ejercicios_tiempo_real")

"""
    Solución del Mini Desafío:
edad = 15 # Ejemplo
if edad <= 12:
    print("Niño")
elif edad <= 17: # Sabemos que tiene entre 13 y 17
    print("Adolescente")
else: # Sabemos que tiene 18 o más
    print("Adulto")
"""

esperar_enter()

# ===========================================================================
# Ejercicio 6: Confusión con el operador ternario
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 6: OPERADOR TERNARIO")

mostrar_seccion("📝 Analiza este código:")
print("""
edad = 20
estado = "Mayor de edad" if edad >= 18 else "Menor de edad"
print(estado)

# Intento incorrecto de ternario múltiple
nivel = "Niño" if edad < 13 else "Adolescente" if edad < 18 else "Adulto"
print(nivel)
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Qué valores tendrán las variables 'estado' y 'nivel'?") # Mayor de edad y Adulto
print("¿Es correcta la sintaxis del segundo caso (nivel)?") # Es correcta pero un poco dificil de leer
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
edad = 20
estado = "Mayor de edad" if edad >= 18 else "Menor de edad"
print(f"estado: {estado}")

# Este código es correcto pero confuso
nivel = "Niño" if edad < 13 else "Adolescente" if edad < 18 else "Adulto"
print(f"nivel: {nivel}")

mostrar_seccion("❓ REFLEXIÓN:")
print("El segundo ejemplo con múltiples condiciones funciona, pero:")
print("1. ¿Es fácil de leer?") # NO, el anidamiento ternario se vuelve muy difícil de descifrar
print("2. ¿Cómo se evalúa de izquierda a derecha?") # La primera parte (X if C1 else Y) se evalúa como una única expresión que reemplaza la parte 'Y' de la siguiente condición: nivel = "Niño" if (edad < 13) else ( ("Adolescente" if (edad < 18) else "Adulto") )
print("3. ¿Cuándo es preferible usar if-elif-else tradicional?") # Siempre que haya más de una condición 'else' anidada. El ternario es ideal para asignaciones simples de UNA condición
esperar_enter()

# ===========================================================================
# Ejercicio 7: Confusión con is vs. ==
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("EJERCICIO 7: OPERADORES IS VS. ==")

mostrar_seccion("📝 Analiza este código:")
print("""
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")
print(f"a is b: {a is b}")
print(f"a == c: {a == c}")
print(f"a is c: {a is c}")
""")

mostrar_seccion("🤔 PREDICCIÓN:")
print("¿Qué resultados esperarías de las cuatro comparaciones?") # Diria que es, True - False - True - True
print("¿Cuál es la diferencia entre '==' e 'is' en Python?") # == compara el valor (si tienen el mismo contenido). is compara la identidad (si apuntan al mismo objeto en memoria)
esperar_enter("Cuando tengas tu predicción, presiona Enter para ver el resultado...")

print("\n✅ RESULTADO:")
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")
print(f"a is b: {a is b}")
print(f"a == c: {a == c}")
print(f"a is c: {a is c}")

mostrar_seccion("❓ REFLEXIÓN:")
print("¿Por qué 'a == b' es True pero 'a is b' es False?") 
# Porque 'a' y 'b' tienen el mismo VALOR ([1, 2, 3]), pero al ser listas (objetos mutables), Python crea DOS OBJETOS distintos en memoria, por lo que no son idénticos

print("¿Cuándo deberías usar 'is' y cuándo deberías usar '=='?")
# Usa '==' para comparar VALOR (ej. números, si dos listas/cadenas son iguales). Usa 'is' solo para comparar IDENTIDAD o con SINGLETONS

print("¿Por qué es especialmente importante entender esto para 'None'?")
# 'None' es un singleton (solo existe una instancia). Es la única forma garantizada de comprobar si una variable está REALMENTE vacía o no asignada, por lo que se debe usar SIEMPRE 'is None' o 'is not None'

esperar_enter()

print("\n✅ EJEMPLO CON None:")
x = None
print(f"x is None: {x is None}")
print(f"x == None: {x == None}")
print("\nAunque ambos funcionan, 'is None' es la forma pythónica correcta.")

esperar_enter()

# ===========================================================================
# Cierre
# ===========================================================================
limpiar_pantalla()
mostrar_titulo("CONCLUSIÓN DE LA EXPLORACIÓN INTERACTIVA")

print("""
Hemos explorado conceptos confusos sobre estructuras condicionales en Python:

1. Indentación y bloques de código
2. Operadores de asignación (=) vs. comparación (==)
3. Evaluación de valores como condiciones (truthy/falsy)
4. Condicionales anidados vs. operadores lógicos
5. Importancia del orden en condiciones encadenadas
6. El operador ternario y sus limitaciones
7. Diferencia entre igualdad (==) e identidad (is)

A continuación, trabajaremos con los ejercicios prácticos para
aplicar estos conceptos de forma correcta y elegante.
""")

esperar_enter("Presiona Enter para finalizar...")

limpiar_pantalla()
print("¡Gracias por participar en la exploración de estructuras condicionales!")
print("Continúa con los ejercicios prácticos.")