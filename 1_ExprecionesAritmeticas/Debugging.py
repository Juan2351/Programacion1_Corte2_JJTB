# Uno
def verificar_permisos(usuario, accion):
    # Verifica primero si existe la clave 'permisos' y luego busca la acción
    return "permisos" in usuario and accion in usuario["permisos"]

# Pruebas
usuario1 = {"id": 1, "nombre": "Juan"}
usuario2 = {"id": 2, "nombre": "Ana", "permisos": ["leer", "escribir"]}

print(verificar_permisos(usuario1, "leer"))   # False (no tiene clave 'permisos')
print(verificar_permisos(usuario2, "leer"))   # True
print(verificar_permisos(usuario2, "borrar")) # False

"""
Explicación:
Evita KeyError al comprobar primero si "permisos" está en el diccionario.
Usa evaluación de cortocircuito (and) para solo evaluar la segunda condición si la primera es verdadera.
"""

# Dos
estudiantes = [
    {"nombre": "Ana", "nota": 85},
    {"nombre": "Luis", "nota": None},
    {"nombre": "Carmen", "nota": 92}
]

# Filtra solo los que tienen nota válida y mayor o igual a 60
aprobados = [e for e in estudiantes if e.get("nota") is not None and e["nota"] >= 60]

print(aprobados)


"""
Explicación:
Usa e.get("nota") para evitar error si falta la clave.
Verifica que la nota no sea None antes de comparar (>= 60).
Excluye automáticamente a los estudiantes sin nota o con nota menor a 60.
"""