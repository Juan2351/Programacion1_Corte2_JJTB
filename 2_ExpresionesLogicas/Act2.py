"""
OPERADORES LÓGICOS CLAROS - Actividad 2
Este código demuestra la comprensión correcta de operadores lógicos en Python.
Muestra cada operador, su uso, reglas de evaluación y aplicaciones prácticas.
"""

print("=" * 70)
print("OPERADORES LÓGICOS EN PYTHON - Comprendiendo las Reglas")
print("=" * 70)
print()

# Regla 1: Operadores Básicos (and, or, not)
print("REGLA 1: OPERADORES LÓGICOS BÁSICOS")
print("-" * 70)
print("Operador 'and': Verdadero solo si AMBOS operandos son verdaderos")
print("Operador 'or': Verdadero si AL MENOS UN operando es verdadero")
print("Operador 'not': INVIERTE el valor booleano (True→False, False→True)")
print()

# Tabla de verdad para 'and'
print("Tabla de verdad para 'and':")
print("True and True =", True and True)
print("True and False =", True and False)
print("False and True =", False and True)
print("False and False =", False and False)
print()

# Tabla de verdad para 'or'
print("Tabla de verdad para 'or':")
print("True or True =", True or True)
print("True or False =", True or False)
print("False or True =", False or True)
print("False or False =", False or False)
print()

# Tabla de verdad para 'not'
print("Tabla de verdad para 'not':")
print("not True =", not True)
print("not False =", not False)
print()

# Regla 2: Precedencia de Operadores
print("REGLA 2: PRECEDENCIA DE OPERADORES")
print("-" * 70)
print("Orden de precedencia: not > and > or")
print("Los paréntesis siempre tienen prioridad máxima")
print()

# Ejemplo de precedencia
a, b, c = True, False, True
resultado1 = a and b or c
resultado2 = a and (b or c)
print(f"Ejemplo con a={a}, b={b}, c={c}")
print("a and b or c =", resultado1)
print("Evaluación: (a and b) or c =", (a and b) or c)
print()
print("a and (b or c) =", resultado2)
print("Evaluación: a and (b or c) =", a and (b or c))
print()

# Regla 3: Evaluación de Cortocircuito
print("REGLA 3: EVALUACIÓN DE CORTOCIRCUITO")
print("-" * 70)
print("'and': Si el primer operando es False, no evalúa el segundo")
print("'or': Si el primer operando es True, no evalúa el segundo")
print()

# Demostración de evaluación de cortocircuito
print("Demostración con funciones:")

def func1():
    print("  - func1() ejecutada")
    return False

def func2():
    print("  - func2() ejecutada")
    return True

print("\nEvaluando: func1() and func2()")
resultado = func1() and func2()
print(f"Resultado: {resultado}")
print("Observación: func2() no se ejecutó porque func1() ya era False")

print("\nEvaluando: func2() or func1()")
resultado = func2() or func1()
print(f"Resultado: {resultado}")
print("Observación: func1() no se ejecutó porque func2() ya era True")
print()

# Aplicación segura
print("Aplicación práctica: Acceso seguro a diccionario")
usuario = {"nombre": "Ana"}
# Sin cortocircuito:
# print(usuario["edad"])  # KeyError!

# Con cortocircuito:
print("Verificación con 'edad' in usuario:", "edad" in usuario and usuario["edad"])
print("Elegante y seguro, no causa error")
print()

# Regla 4: Comparación vs Identidad
print("REGLA 4: COMPARACIÓN (==) VS IDENTIDAD (is)")
print("-" * 70)
print("'==' compara VALORES - ¿Tienen el mismo contenido?")
print("'is' compara IDENTIDAD - ¿Son el mismo objeto en memoria?")
print()

lista1 = [1, 2, 3]
lista2 = [1, 2, 3]  # Mismo contenido, objeto diferente
lista3 = lista1     # Misma referencia

print(f"lista1 = {lista1}")
print(f"lista2 = {lista2}")
print(f"lista3 = lista1")
print()

print("Comparación (==):")
print("lista1 == lista2:", lista1 == lista2)  # True - mismo contenido
print("lista1 == lista3:", lista1 == lista3)  # True - mismo contenido
print()

print("Identidad (is):")
print("lista1 is lista2:", lista1 is lista2)  # False - diferentes objetos
print("lista1 is lista3:", lista1 is lista3)  # True - mismo objeto
print()

print("Caso especial: Números y cadenas pequeños")
a = 256
b = 256
print(f"a = {a}, b = {b}")
print("a == b:", a == b)  # True - mismo valor
print("a is b:", a is b)  # Generalmente True para números pequeños (implementación específica)

c = 257
d = 257
print(f"c = {c}, d = {d}")
print("c == d:", c == d)  # True - mismo valor
print("c is d:", c is d)  # Puede ser False (depende de la implementación)

print("\n⚠️ ADVERTENCIA: Usar 'is' solo para comparar con None, True, False")
print("x is None, x is not None, x is True - Casos de uso correctos")
print()

# Regla 5: Valores Truthy y Falsy
print("REGLA 5: VALORES TRUTHY Y FALSY")
print("-" * 70)
print("Python convierte valores a booleanos en contexto lógico")
print()

print("Valores que evalúan a False (Falsy):")
falsy = [0, 0.0, "", [], {}, None, False]
for val in falsy:
    print(f"  • {val!r} → {bool(val)}")

print("\nValores que evalúan a True (Truthy): Todo lo demás, incluyendo:")
truthy = [1, 0.1, "hola", [0], {'a': 0}, True, ' ']
for val in truthy:
    print(f"  • {val!r} → {bool(val)}")

print("\nImplicaciones:")
print("  • if variable: ⟹ verifica si variable no está vacía o es cero")
print("  • if lista: ⟹ verifica si lista tiene al menos un elemento")
print("  • if not cadena: ⟹ verifica si cadena está vacía")
print()

# Regla 6: Operadores de Pertenencia
print("REGLA 6: OPERADORES DE PERTENENCIA (in, not in)")
print("-" * 70)
print("'in': Verifica si un elemento está en una colección")
print("'not in': Verifica si un elemento NO está en una colección")
print()

# Ejemplos con diferentes colecciones
frutas = ["manzana", "naranja", "plátano"]
print(f"frutas = {frutas}")
print("'manzana' in frutas:", 'manzana' in frutas)
print("'pera' in frutas:", 'pera' in frutas)
print("'pera' not in frutas:", 'pera' not in frutas)
print()

# Con cadenas
palabra = "Python"
print(f"palabra = '{palabra}'")
print("'P' in palabra:", 'P' in palabra)
print("'p' in palabra:", 'p' in palabra)  # Sensible a mayúsculas/minúsculas
print("'th' in palabra:", 'th' in palabra)
print()

# Con diccionarios (verifica claves, no valores)
persona = {"nombre": "Juan", "edad": 30}
print(f"persona = {persona}")
print("'nombre' in persona:", 'nombre' in persona)
print("'Juan' in persona:", 'Juan' in persona)  # No está como clave
print("'Juan' in persona.values():", 'Juan' in persona.values())  # Buscar en valores
print()

# Regla 7: Comparaciones Encadenadas
print("REGLA 7: COMPARACIONES ENCADENADAS")
print("-" * 70)
print("Python permite encadenar comparaciones de forma natural")
print()

x = 5
print(f"x = {x}")
print("x > 0 and x < 10:", x > 0 and x < 10)
print("0 < x < 10:", 0 < x < 10)  # Equivalente pero más legible
print()

edad = 25
print(f"edad = {edad}")
print("18 <= edad <= 65:", 18 <= edad <= 65)  # Rango válido
print()

# Regla 8: Retorno de Operadores Lógicos
print("REGLA 8: VALORES DE RETORNO")
print("-" * 70)
print("'and': Retorna el PRIMER valor FALSY o el ÚLTIMO valor")
print("'or': Retorna el PRIMER valor TRUTHY o el ÚLTIMO valor")
print()

# Ejemplos de retorno
print("'hola' and 0:", 'hola' and 0)  # 0 (primer valor falsy)
print("'' and 'mundo':", '' and 'mundo')  # '' (primer valor falsy)
print("'hola' and 'mundo':", 'hola' and 'mundo')  # 'mundo' (último valor)
print()

print("'hola' or 0:", 'hola' or 0)  # 'hola' (primer valor truthy)
print("'' or 0 or 'mundo':", '' or 0 or 'mundo')  # 'mundo' (primer valor truthy)
print("0 or '':", 0 or '')  # '' (último valor)
print()

# Aplicación: Valor predeterminado
usuario_input = ""
nombre = usuario_input or "Invitado"
print(f"Entrada usuario: '{usuario_input}'")
print(f"nombre = usuario_input or 'Invitado' → {nombre}")

usuario_input = "Ana"
nombre = usuario_input or "Invitado"
print(f"Entrada usuario: '{usuario_input}'")
print(f"nombre = usuario_input or 'Invitado' → {nombre}")
print()

# Ejemplos del Mundo Real
print("=" * 70)
print("EJEMPLOS DEL MUNDO REAL")
print("=" * 70)
print()

# Ejemplo 1: Validación de Formularios
print("Ejemplo 1: Validación de Formularios")
print("-" * 50)
username = "user123"
password = "abc"

es_valido = (len(username) >= 3 and len(username) <= 15 and 
             len(password) >= 8 and not password.isalpha())

print(f"Username: '{username}', Password: '{password}'")
print(f"¿Son válidas las credenciales?: {es_valido}")
print("Razón: La contraseña es demasiado corta y solo tiene letras")
print()

# Ejemplo 2: Procesamiento Condicional
print("Ejemplo 2: Procesamiento Condicional")
print("-" * 50)
carrito = ["manzana", "naranja", "plátano"]
descuento_disponible = True

# Sin cortocircuito
print(f"Carrito: {carrito}")
print("Sin cortocircuito:")
print("if carrito:")
print("    if descuento_disponible:")
print("        precio = calcular_total() * 0.9")
print("    else:")
print("        precio = calcular_total()")
print("else:")
print("    precio = 0")

# Con cortocircuito
print("\nCon cortocircuito:")
print("precio = carrito and (calcular_total() * (0.9 if descuento_disponible else 1)) or 0")
print()

# Ejemplo 3: Control de Acceso
print("Ejemplo 3: Control de Acceso")
print("-" * 50)

usuario = {
    "autenticado": True,
    "permisos": ["leer", "escribir"],
    "rol": "editor",
    "premium": False
}

print(f"Usuario: {usuario}")
print()

# Verificaciones de acceso
puede_leer = (usuario["autenticado"] and 
              ("leer" in usuario["permisos"] or 
               usuario["rol"] in ["admin", "editor"]))

puede_borrar = (usuario["autenticado"] and 
                ("borrar" in usuario["permisos"] or 
                 usuario["rol"] == "admin"))

puede_ver_premium = (usuario["autenticado"] and 
                    (usuario["premium"] or 
                     usuario["rol"] == "admin"))

print(f"¿Puede leer?: {puede_leer}")
print(f"¿Puede borrar?: {puede_borrar}")
print(f"¿Puede ver contenido premium?: {puede_ver_premium}")
print()

print("=" * 70)
print("MEJORES PRÁCTICAS")
print("=" * 70)
print()

print("1. Usar paréntesis para claridad:")
print("   ✅ if (edad >= 18) and (tiene_licencia):")
print("   ❌ if edad >= 18 and tiene_licencia:  # Funciona pero menos clara")
print()

print("2. Aprovechar la evaluación de cortocircuito:")
print("   ✅ if 'edad' in usuario and usuario['edad'] >= 18:")
print("   ❌ if usuario['edad'] >= 18:  # Puede dar KeyError")
print()

print("3. Preferir comparaciones encadenadas:")
print("   ✅ if 0 <= x <= 100:")
print("   ❌ if x >= 0 and x <= 100:  # Funciona pero menos elegante")
print()

print("4. Usar 'is' correctamente:")
print("   ✅ if valor is None:  # Correcto")
print("   ❌ if valor == None:  # Funciona pero menos idiomático")
print()

print("5. Aprovechar valores truthy/falsy:")
print("   ✅ if lista:  # Verifica si no está vacía")
print("   ❌ if len(lista) > 0:  # Funciona pero menos conciso")
print()

print("=" * 70)
print("¡Ahora entiendes cómo funcionan los operadores lógicos en Python!")
print("=" * 70)