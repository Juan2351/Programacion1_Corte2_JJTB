usuarios = [
    {
        "id": 1,
        "nombre": "Admin",
        "roles": ["admin"],
        "permisos": ["leer", "escribir", "eliminar"],
        "plan": "premium",
        "activo": True,
        "edad": 35
    },
    {
        "id": 2,
        "nombre": "Usuario Regular",
        "roles": ["usuario"],
        "permisos": ["leer"],
        "plan": "basico",
        "activo": True,
        "edad": 17
    },
    {
        "id": 3,
        "nombre": "Usuario Premium Adulto",
        "roles": ["usuario"],
        "permisos": ["leer", "comentar"],
        "plan": "premium",
        "activo": True,
        "edad": 25
    },
    {
        "id": 4,
        "nombre": "Usuario Inactivo",
        "roles": ["usuario"],
        "permisos": ["leer"],
        "plan": "premium",
        "activo": False,
        "edad": 30
    }
]

recursos = [
    {
        "id": 1,
        "nombre": "Panel Admin",
        "requiere_rol": ["admin"],
        "requiere_permiso": "eliminar",
        "solo_adultos": False
    },
    {
        "id": 2,
        "nombre": "Contenido Premium",
        "requiere_rol": ["usuario", "admin"],
        "requiere_permiso": "leer",
        "solo_premium": True,
        "solo_adultos": False
    },
    {
        "id": 3,
        "nombre": "Contenido para Adultos",
        "requiere_rol": ["usuario", "admin"],
        "requiere_permiso": "leer",
        "solo_premium": False,
        "solo_adultos": True
    }
]

def puede_acceder_recurso(usuario, recurso):
    """
    Determina si un usuario puede acceder a un recurso específico.
    
    Args:
        usuario (dict): Diccionario con datos del usuario.
        recurso (dict): Diccionario con datos del recurso.
        
    Returns:
        tuple: (acceso, motivo) donde 'acceso' es un booleano y 'motivo' explica la decisión.
    """

    # 1️. Verificar si el usuario está activo
    if not usuario["activo"]:
        return False, "Usuario inactivo"

    # 2️. Verificar si el rol del usuario está permitido
    if "requiere_rol" in recurso:
        tiene_rol = any(rol in recurso["requiere_rol"] for rol in usuario["roles"])
        if not tiene_rol:
            return False, f"Requiere rol: {recurso['requiere_rol']}"

    # 3️. Verificar permisos
    if "requiere_permiso" in recurso and recurso["requiere_permiso"] not in usuario["permisos"]:
        return False, f"Falta permiso: {recurso['requiere_permiso']}"

    # 4️. Verificar plan premium
    if recurso.get("solo_premium", False) and usuario["plan"] != "premium":
        return False, "Requiere plan premium"

    # 5️. Verificar restricción de edad
    if recurso.get("solo_adultos", False) and usuario["edad"] < 18:
        return False, "Solo para mayores de 18 años"

    # Si pasa todas las verificaciones, tiene acceso
    return True, "Acceso permitido"

def probar_accesos():
    """Prueba todas las combinaciones de usuario y recurso."""
    for usuario in usuarios:
        print(f"\nUsuario: {usuario['nombre']} ({usuario['roles'][0]})")
        print("-" * 50)
        for recurso in recursos:
            acceso, motivo = puede_acceder_recurso(usuario, recurso)
            print(f"Recurso: {recurso['nombre']}")
            print(f"Acceso: {'PERMITIDO' if acceso else 'DENEGADO'}")
            print(f"Motivo: {motivo}")
            print()

if __name__ == '__main__':
    probar_accesos()


"""
Explicación General

Autenticación básica: Si el usuario no está activo, se corta la evaluación inmediatamente (evaluación de cortocircuito).

Roles: Se verifica con any() si al menos uno de los roles del usuario está en la lista requerida.

Permisos: Se usa el operador in para comprobar permisos específicos.

Plan: Se emplea get() con un valor por defecto para verificar si el recurso requiere plan premium.

Edad: Se aplica and y not para bloquear a menores en contenido restringido.

El sistema combina todos los operadores lógicos (and, or, not, in, any) en un flujo realista de control de acceso, demostrando cómo las expresiones booleanas modelan decisiones complejas en software.
"""