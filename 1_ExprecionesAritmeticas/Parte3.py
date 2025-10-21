# Parte 3.1

def validar_datos(nombre, email, edad, password):
    return (nombre and 2 <= len(nombre) <= 30 and
            email and '@' in email and
            edad and edad >= 18 and
            password and len(password) >= 8)

print(validar_datos("Ana", "ana@email.com", 25, "secreto123"))  # Debe ser True
print(validar_datos("", "no-email", 15, "123"))  # Debe ser False

"""
Resultado:
True, False
Explicación:
Cada condición se evalúa con operadores lógicos:
"""


#Parte 3.2

def puede_acceder(usuario, permiso_requerido, lista_negra):
    return (usuario["autenticado"] and
            (usuario["admin"] or permiso_requerido in usuario["permisos"]) and
            usuario["id"] not in lista_negra)

admin = {
    "id": 1,
    "autenticado": True,
    "admin": True,
    "permisos": ["leer", "escribir"]
}

usuario_normal = {
    "id": 2,
    "autenticado": True,
    "admin": False,
    "permisos": ["leer"]
}

usuario_bloqueado = {
    "id": 3,
    "autenticado": True,
    "admin": False,
    "permisos": ["leer", "escribir"]
}

lista_negra = [3, 4]

print(puede_acceder(admin, "borrar", lista_negra))            # True
print(puede_acceder(usuario_normal, "leer", lista_negra))     # True
print(puede_acceder(usuario_normal, "escribir", lista_negra)) # False
print(puede_acceder(usuario_bloqueado, "leer", lista_negra))  # False


"""
Resultado:
True
True
False
False

Explicación:

La primera condición (usuario["autenticado"]) garantiza que solo usuarios activos puedan evaluar las demás reglas.

Luego, el or permite que un administrador tenga acceso automático, o que el usuario pueda acceder si tiene el permiso necesario.

Finalmente, not in excluye a usuarios bloqueados (por ID en la lista negra).

La expresión aprovecha la evaluación de cortocircuito, deteniéndose al primer fallo.
"""


# Parte 3.3

def obtener_valor_seguro(diccionario, clave, predeterminado=None):
    return diccionario[clave] if clave in diccionario else predeterminado
config = {"timeout": 30, "retries": 3}

print(obtener_valor_seguro(config, "timeout"))      # 30
print(obtener_valor_seguro(config, "cache"))        # None
print(obtener_valor_seguro(config, "cache", 60))    # 60


"""
Resultado:
30, None, 60

Explicación:
La función evita errores de tipo KeyError al verificar primero si la clave existe con in.
Si está presente, devuelve su valor; de lo contrario, retorna el valor por defecto definido en predeterminado.
Es una forma segura y compacta de acceder a datos en un diccionario sin usar .get().
"""


# Parte 3.4

def filtrar_productos(productos, precio_min, precio_max, categoria=None):
    return [
        p for p in productos
        if precio_min <= p["precio"] <= precio_max and
           p["disponible"] and
           (categoria is None or p["categoria"] == categoria)
    ]
productos = [
    {"nombre": "Laptop", "precio": 1200, "categoria": "Electrónica", "disponible": True},
    {"nombre": "Teléfono", "precio": 800, "categoria": "Electrónica", "disponible": False},
    {"nombre": "Libro", "precio": 15, "categoria": "Libros", "disponible": True},
    {"nombre": "Audífonos", "precio": 200, "categoria": "Electrónica", "disponible": True},
]

print(filtrar_productos(productos, 0, 500))
print(filtrar_productos(productos, 100, 1000, "Electrónica"))



"""
[{'nombre': 'Libro', 'precio': 15, 'categoria': 'Libros', 'disponible': True}, {'nombre': 'Audífonos', 'precio': 200, 'categoria': 'Electrónica', 'disponible': True}]
[{'nombre': 'Audífonos', 'precio': 200, 'categoria': 'Electrónica', 'disponible': True}]

Explicación:
La comprensión de listas combina múltiples condiciones:

Filtra por rango de precio usando <=.

Verifica disponibilidad con p["disponible"].

Si se especifica categoría, la incluye en la comparación con or.
El resultado es una lista de productos que cumplen todos los criterios lógicos definidos.
"""


# Parte 3.5

def evaluar_riesgo(cliente):
    """
    Evalúa si un cliente tiene bajo riesgo crediticio.

    Criterios:
    - Score crediticio alto (>700) O
    - Ingreso anual >50000 Y historial > 2 años O
    - Cliente VIP Y sin deudas pendientes
    """
    return (cliente["score_crediticio"] > 700 or
            (cliente["ingreso_anual"] > 50000 and cliente["años_historial"] > 2) or
            (cliente["vip"] and not cliente["deudas_pendientes"]))
cliente1 = {
    "nombre": "Ana García",
    "score_crediticio": 720,
    "ingreso_anual": 45000,
    "años_historial": 3,
    "vip": False,
    "deudas_pendientes": False
}

cliente2 = {
    "nombre": "Luis Pérez",
    "score_crediticio": 680,
    "ingreso_anual": 60000,
    "años_historial": 4,
    "vip": False,
    "deudas_pendientes": False
}

cliente3 = {
    "nombre": "Carmen Ruiz",
    "score_crediticio": 690,
    "ingreso_anual": 30000,
    "años_historial": 1,
    "vip": True,
    "deudas_pendientes": False
}

print(evaluar_riesgo(cliente1))  # True
print(evaluar_riesgo(cliente2))  # True
print(evaluar_riesgo(cliente3))  # True



"""
Resultado:
True, True, True

Explicación:
Cada cliente cumple al menos una de las condiciones que definen bajo riesgo:

Ana tiene un puntaje crediticio superior a 700.

Luis posee alto ingreso y suficiente historial.

Carmen es cliente VIP y no tiene deudas.
El uso de or permite aceptar distintas combinaciones de condiciones, mientras que and exige que ambas se cumplan en cada subcriterio.
"""