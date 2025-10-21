#!/usr/bin/env python3
"""
EJERCICIOS PARA ESTUDIANTES - MANEJO DE EXCEPCIONES
Completa estos ejercicios mientras exploras los conceptos confusos de manejo de excepciones.

REGLAS DE SOLUCIÓN:
1. Usar excepciones específicas.
2. Proporcionar feedback claro al usuario.
3. Usar try-except-else-finally para su propósito.
4. Lanzar excepciones con mensajes informativos.
5. Usar raise sin argumentos para re-lanzar manteniendo el stacktrace.
"""

import os
import time
import json
from typing import List, Any, Tuple

# ===========================================================================
# Ejercicio 1: Encuentra y arregla el except desnudo
# ===========================================================================
print("\n--- EJERCICIO 1: ARREGLA EL EXCEPT DESNUDO ---")
print("Esta función tiene un except desnudo. Arréglalo para capturar excepciones específicas.")
print()

def calcular_promedio(numeros: List[Any]) -> float | None:
    """
    Calcula el promedio de una lista de números.
    SOLUCIÓN: Usa manejo de excepciones específico en lugar de except desnudo.
    """
    try:
        total = sum(numeros)
        promedio = total / len(numeros)
        return promedio
    except ZeroDivisionError: # Maneja lista vacía
        print("❌ Error: No se puede calcular el promedio de una lista vacía.")
        return None
    except TypeError: # Maneja elementos no numéricos (sum() fallaría)
        # ¿Qué pasa si hay un error de tipeo en el nombre de la variable?
        # Respuesta: Un 'except:' desnudo lo tragaría. Al usar TypeError, sabemos que fue un problema de datos.
        print("❌ Error: Los elementos de la lista deben ser números.")
        return None

# Prueba tu arreglo:
print(f"Promedio [1, 2, 3]: {calcular_promedio([1, 2, 3])}")      # 2.0
print(f"Promedio []: {calcular_promedio([])}")                  # Maneja ZeroDivisionError
print(f"Promedio [1, 2, 'a']: {calcular_promedio([1, 2, 'a'])}") # Maneja TypeError

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 2: Añade retroalimentación al usuario
# ===========================================================================
print("\n--- EJERCICIO 2: AÑADE RETROALIMENTACIÓN ---")
print("Este código falla silenciosamente. Añade mensajes apropiados.")
print()

def guardar_datos(datos: dict, archivo: str) -> bool:
    """
    Guarda datos en un archivo.
    SOLUCIÓN: Añade manejo de excepciones Y feedback al usuario para errores de I/O.
    """
    try:
        with open(archivo, 'w') as f:
            f.write(json.dumps(datos, indent=4))
        print(f"✅ Éxito: Datos guardados correctamente en '{archivo}'.")
        return True
    except PermissionError as e:
        # ¿Nunca sabremos qué salió mal?
        # Respuesta: ¡Ahora sí! Reportamos el error de permisos.
        print(f"❌ Error de Permisos: No tienes permiso para escribir en '{archivo}'.")
        print(f"   Detalle: {e}")
        return False
    except IOError as e:
        # Captura otros errores de I/O, como ruta inválida o disco lleno.
        print(f"❌ Error de I/O: Fallo al intentar escribir en el archivo '{archivo}'.")
        print(f"   Detalle: {e}")
        return False

# Prueba tu arreglo:
guardar_datos({"usuario": "Ana"}, "datos.txt")
# Simulación de error de permiso (en muchos sistemas, esta ruta fallará):
guardar_datos({"usuario": "Ana"}, "/ruta/invalida/datos.txt")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 3: Usa else y finally correctamente
# ===========================================================================
print("\n--- EJERCICIO 3: USA ELSE Y FINALLY ---")
print("Implementa un manejo completo de archivos con else y finally.")
print()

def procesar_archivo(nombre_archivo: str) -> str | None:
    """
    Lee y procesa un archivo.
    SOLUCIÓN: Implementa try-except-else-finally para flujo y limpieza.
    """
    archivo = None
    try:
        # try: abrir y leer archivo
        archivo = open(nombre_archivo, 'r')
        contenido = archivo.read()
    except FileNotFoundError:
        # except: manejar FileNotFoundError
        print(f"❌ Error: Archivo '{nombre_archivo}' no encontrado.")
        return None
    else:
        # else: procesar los datos (solo si lectura exitosa)
        # ¿En qué se diferencia else de finally?
        # Respuesta: Else se ejecuta SOLO si NO hubo excepción.
        print(f"✅ Éxito: Archivo leído. Contenido (primeras 20 chars): '{contenido[:20]}...'")
        return f"Procesado: {len(contenido)} caracteres"
    finally:
        # finally: asegurar que el archivo se cierre
        # ¿Qué pasa si hay un return en try?
        # Respuesta: El finally se ejecuta antes del return. Esto garantiza el cierre.
        if archivo:
            archivo.close()
            print(f"✨ Limpieza: Archivo '{nombre_archivo}' cerrado en finally.")

# Crear un archivo de prueba
with open("existente.txt", "w") as f:
    f.write("Este es el contenido de un archivo existente.")

# Prueba tu implementación:
procesar_archivo("existente.txt")
procesar_archivo("faltante.txt")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 4: Lanza excepciones apropiadas
# ===========================================================================
print("\n--- EJERCICIO 4: LANZA EXCEPCIONES ---")
print("Implementa validación con excepciones específicas.")
print()

def crear_usuario(nombre_usuario: str, edad: Any, email: str) -> dict:
    """
    Crea un nuevo usuario con validación.
    SOLUCIÓN: Lanza excepciones específicas (ValueError, TypeError) con mensajes claros.
    """
    
    # nombre_usuario tiene menos de 3 caracteres (ValueError)
    if len(nombre_usuario) < 3:
        raise ValueError(f"El nombre de usuario ('{nombre_usuario}') debe tener al menos 3 caracteres.")
    
    # edad no es un entero (TypeError)
    if not isinstance(edad, int):
        # ¿Qué pasa si hay un error de tipeo en el nombre de la variable?
        # Respuesta: Si no especificamos el tipo, el llamador no sabría que esperar. Usamos TypeError.
        raise TypeError(f"La edad debe ser un número entero, no un '{type(edad).__name__}'.")
        
    # edad es negativa o mayor a 150 (ValueError)
    if not 0 <= edad <= 150:
        raise ValueError(f"La edad ({edad}) debe estar entre 0 y 150.")
        
    # email no contiene '@' (ValueError)
    if '@' not in email:
        raise ValueError(f"El email ('{email}') no es válido: debe contener el carácter '@'.")
        
    return {"nombre": nombre_usuario, "edad": edad, "email": email}

# Prueba tu implementación (con manejo para no romper el script):
print("\n--- Pruebas de Validación ---")
try:
    print(f"Usuario válido: {crear_usuario('Ana', 25, 'ana@example.com')}")
except Exception as e:
    print(f"Prueba Fallida Inesperadamente: {e}")

try:
    crear_usuario("Ab", 25, "ana@example.com")
except ValueError as e:
    print(f"Prueba 'nombre corto' capturada: {e}")

try:
    crear_usuario("Ana", "25", "ana@example.com")
except TypeError as e:
    print(f"Prueba 'edad no entera' capturada: {e}")

try:
    crear_usuario("Ana", -5, "ana@example.com")
except ValueError as e:
    print(f"Prueba 'edad negativa' capturada: {e}")

try:
    crear_usuario("Ana", 25, "anaexample.com")
except ValueError as e:
    print(f"Prueba 'email inválido' capturada: {e}")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 5: Crea excepciones personalizadas
# ===========================================================================
print("\n--- EJERCICIO 5: EXCEPCIONES PERSONALIZADAS ---")
print("Crea excepciones personalizadas para un sistema bancario.")
print()

# SOLUCIÓN: Clases de excepción personalizadas
class SaldoInsuficienteError(Exception):
    """Lanzada cuando se intenta retirar más dinero del disponible."""
    def __init__(self, saldo: float, monto: float):
        self.saldo = saldo
        self.monto = monto
        super().__init__(f"❌ Saldo insuficiente: necesitas ${monto:.2f}, pero solo tienes ${saldo:.2f}")

class MontoInvalidoError(Exception):
    """Lanzada cuando el monto de una transacción es cero o negativo."""
    def __init__(self, monto: float):
        super().__init__(f"❌ Monto inválido: el monto ({monto:.2f}) debe ser mayor a cero.")

def retirar(saldo: float, monto: float) -> float:
    """
    Retira dinero de una cuenta.
    SOLUCIÓN: Lanza MontoInvalidoError y SaldoInsuficienteError.
    """
    
    # Lanza MontoInvalidoError si monto <= 0
    if monto <= 0:
        raise MontoInvalidoError(monto)
        
    # Lanza SaldoInsuficienteError si monto > saldo
    if monto > saldo:
        raise SaldoInsuficienteError(saldo, monto)
        
    # Retorna nuevo saldo si exitoso
    print(f"✅ Retiro exitoso: ${monto:.2f} retirado de ${saldo:.2f}")
    return saldo - monto

# Prueba tu implementación:
print("\n--- Pruebas de Retiro ---")
try:
    nuevo_saldo = retirar(100, 50)
    print(f"Nuevo Saldo: {nuevo_saldo:.2f}")
except Exception as e:
    print(f"Error inesperado: {e}")

try:
    retirar(100, 150)
except SaldoInsuficienteError as e:
    print(f"Error capturado (Saldo Insuficiente): {e}")

try:
    retirar(100, -10)
except MontoInvalidoError as e:
    print(f"Error capturado (Monto Inválido): {e}")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 6: Maneja excepciones en bucles
# ===========================================================================
print("\n--- EJERCICIO 6: EXCEPCIONES EN BUCLES ---")
print("Procesa una lista con manejo de errores.")
print()

def procesar_lista_numeros(lista_strings: List[str]) -> Tuple[List[int], List[Tuple[str, str]]]:
    """
    Convierte strings a números y los duplica.
    SOLUCIÓN: Usa try/except DENTRO del bucle para continuar el procesamiento.
    """
    resultados_exitosos = []
    lista_errores = []
    
    # ¿Qué pasa si hay un error de tipeo en el nombre de la variable?
    # Respuesta: El error de tipeo (TypeError) en los datos será capturado y el bucle continuará.
    for item in lista_strings:
        try:
            numero = int(item)
            resultados_exitosos.append(numero * 2)
        except ValueError as e:
            # Si falla, registra el error pero continúa con los demás
            lista_errores.append((item, str(e)))
        except Exception as e:
            # Captura errores inesperados para ser robustos
            lista_errores.append((item, f"Error Inesperado: {e}"))
            
    # Retorna tupla (resultados_exitosos, lista_errores)
    return resultados_exitosos, lista_errores

# Prueba tu implementación:
resultados, errores = procesar_lista_numeros(["1", "2", "abc", "4", "xyz", "0.5"])
print(f"Exitosos: {resultados}")
print(f"Errores (item, detalle): {errores}")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 7: Re-lanza excepciones apropiadamente
# ===========================================================================
print("\n--- EJERCICIO 7: RE-LANZA EXCEPCIONES ---")
print("Registra errores pero permite que el llamador los maneje.")
print()

def operacion_critica(valor: str) -> float | None:
    """
    Realiza operación crítica con logging.
    SOLUCIÓN: Registra el error (print) y usa 'raise' sin argumentos para re-lanzar.
    """
    try:
        # Intenta procesar valor (convertir y dividir)
        resultado = 100 / int(valor)
        return resultado
    except (ValueError, ZeroDivisionError) as e:
        # Si falla, registra el error (print)
        print(f"🚨 LOG (operacion_critica): Fallo al procesar el valor '{valor}'. Detalle: {e}")
        # Re-lanza la excepción para que el llamador pueda manejarla
        # ¡Nunca sabremos qué salió mal!
        # Respuesta: Sí lo sabemos (está registrado) Y el llamador también lo sabrá.
        raise # Re-lanza la excepción original, manteniendo el traceback
    except Exception as e:
        print(f"🚨 LOG (operacion_critica): Error crítico inesperado: {e}")
        raise

# Prueba tu implementación:
print("\n--- Pruebas de Re-lanzamiento ---")
print(f"Resultado '10': {operacion_critica('10')}")

try:
    operacion_critica("0")  # Debería registrar y re-lanzar
except ZeroDivisionError:
    print("✅ Llamador: Manejo el ZeroDivisionError recibido.")
except ValueError:
    print("❌ Llamador: Se esperaba un ZeroDivisionError, no un ValueError.")
except Exception as e:
    print(f"❌ Llamador: Error genérico inesperado: {e}")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 8: Excepción con múltiples except
# ===========================================================================
print("\n--- EJERCICIO 8: MÚLTIPLES EXCEPT ---")
print("Maneja diferentes tipos de errores de manera diferente.")
print()

def calculadora_segura(operacion: str, a: Any, b: Any) -> Any:
    """
    Realiza operaciones matemáticas con manejo de errores.
    SOLUCIÓN: Implementa try con múltiples except para ZeroDivisionError y TypeError.
    """
    try:
        if operacion == "suma":
            return a + b
        elif operacion == "resta":
            return a - b
        elif operacion == "multiplicacion":
            return a * b
        elif operacion == "division":
            return a / b
        else:
            # ValueError: retorna mensaje específico para operación inválida
            raise ValueError(f"Operación inválida: '{operacion}'.")
    except ZeroDivisionError:
        # ZeroDivisionError: retorna mensaje específico
        print("❌ Error: No se permite la división por cero.")
        return "División por cero"
    except TypeError:
        # TypeError: retorna mensaje específico
        # ¿Qué pasa si el usuario presiona Ctrl+C?
        # Respuesta: KeyboardInterrupt no será atrapado por ZeroDivisionError ni TypeError.
        print("❌ Error: Los operandos deben ser del mismo tipo numérico.")
        return "Error de tipo"
    except ValueError as e:
        # ValueError: retorna mensaje específico
        return f"Error de valor: {e}"

# Prueba tu implementación:
print("\n--- Pruebas de Calculadora Segura ---")
print(f"Suma 10, 5: {calculadora_segura('suma', 10, 5)}")          # 15
print(f"División 10, 0: {calculadora_segura('division', 10, 0)}")  # Maneja división por cero
print(f"Suma 10, '5': {calculadora_segura('suma', 10, '5')}")      # Maneja error de tipo
print(f"Operación 'invalida': {calculadora_segura('invalida', 10, 5)}") # Maneja operación inválida

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 9: Contexto de excepción
# ===========================================================================
print("\n--- EJERCICIO 9: CONTEXTO DE EXCEPCIÓN ---")
print("Preserva el contexto al lanzar nuevas excepciones.")
print()

def parsear_configuracion(json_string: str) -> dict:
    """
    Parsea configuración JSON.
    SOLUCIÓN: Lanza ValueError usando 'from' para preservar el error original (json.JSONDecodeError).
    """
    try:
        # Intenta parsear JSON
        config = json.loads(json_string)
        return config
    except json.JSONDecodeError as e:
        # Si falla, lanza ValueError con 'from' para preservar el error original
        # ¡Nunca sabremos qué salió mal!
        # Respuesta: Al usar 'from e', la excepción original (JSONDecodeError) se adjunta a la nueva.
        raise ValueError("Error al parsear la configuración: el formato JSON es incorrecto.") from e

# Prueba tu implementación:
print("\n--- Pruebas de Contexto de Excepción ---")
print(f"JSON Válido: {parsear_configuracion('{\"nombre\": \"Ana\"}')}")

try:
    parsear_configuracion('json invalido')
except ValueError as e:
    print(f"Error principal capturado: {e}")
    print(f"Causado por (excepción original): {e.__cause__}")

print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Ejercicio 10: Proyecto completo
# ===========================================================================
print("\n--- EJERCICIO 10: PROYECTO COMPLETO ---")
print("Crea un sistema de gestión de inventario con manejo completo de excepciones.")
print()

# SOLUCIÓN: Excepciones personalizadas para el inventario
class ErrorInventario(Exception):
    """Clase base para todos los errores de inventario."""
    pass
 
class ProductoNoEncontrado(ErrorInventario):
    """Lanzada cuando se busca un producto inexistente."""
    def __init__(self, codigo: str):
        super().__init__(f"El producto con código '{codigo}' no fue encontrado.")

class StockInsuficiente(ErrorInventario):
    """Lanzada cuando se intenta retirar más stock del disponible."""
    def __init__(self, codigo: str, solicitado: int, disponible: int):
        super().__init__(f"Stock insuficiente para '{codigo}'. Solicitado: {solicitado}, Disponible: {disponible}.")

class Inventario:
    """Sistema de inventario con manejo completo de excepciones."""
    
    def __init__(self):
        self.productos: dict[str, dict] = {}
    
    def agregar_producto(self, codigo: str, nombre: str, cantidad: int):
        """
        Añade producto al inventario.
        SOLUCIÓN: Validar cantidad y código existente.
        """
        if not isinstance(cantidad, int) or cantidad <= 0:
             raise ValueError(f"La cantidad debe ser un entero positivo, no '{cantidad}'.")
        
        if codigo in self.productos:
            # ¿Qué pasa si el usuario presiona Ctrl+C?
            # Respuesta: No es capturado por nuestra excepción, lo cual es correcto.
            raise KeyError(f"El producto con código '{codigo}' ya existe.")
            
        self.productos[codigo] = {"nombre": nombre, "cantidad": cantidad}
        print(f"✅ Agregado: {nombre} ({cantidad} unidades)")
    
    def retirar_stock(self, codigo: str, cantidad: int):
        """
        Retira cantidad de un producto.
        SOLUCIÓN: Validar existencia y stock.
        """
        if codigo not in self.productos:
            raise ProductoNoEncontrado(codigo)
            
        if not isinstance(cantidad, int) or cantidad <= 0:
             raise ValueError(f"La cantidad de retiro debe ser un entero positivo, no '{cantidad}'.")
             
        stock_actual = self.productos[codigo]["cantidad"]
        if cantidad > stock_actual:
            # ¡Nunca sabremos qué salió mal!
            # Respuesta: ¡Ahora sí! La excepción StockInsuficiente da los detalles exactos.
            raise StockInsuficiente(codigo, cantidad, stock_actual)
            
        self.productos[codigo]["cantidad"] -= cantidad
        print(f"✅ Retiro: {cantidad} unidades de {self.productos[codigo]['nombre']}. Stock restante: {self.productos[codigo]['cantidad']}")
    
    def obtener_producto(self, codigo: str) -> dict:
        """
        Obtiene información de un producto.
        SOLUCIÓN: Lanzar ProductoNoEncontrado si no existe.
        """
        if codigo not in self.productos:
            raise ProductoNoEncontrado(codigo)
        return self.productos[codigo]

# Prueba tu implementación:
print("\n--- Pruebas de Inventario ---")
inventario = Inventario()
inventario.agregar_producto("001", "Laptop", 10)

try:
    inventario.agregar_producto("001", "Laptop", 5) # Prueba KeyError
except KeyError as e:
    print(f"Error capturado (Clave Duplicada): {e}")

try:
    print(f"Producto: {inventario.obtener_producto('001')}")
    inventario.retirar_stock("001", 5)
    inventario.retirar_stock("001", 10) # Prueba Stock Insuficiente
except StockInsuficiente as e:
    print(f"Error capturado (Stock Insuficiente): {e}")
except ProductoNoEncontrado as e:
    print(f"Error capturado (Producto No Encontrado): {e}")
except Exception as e:
    print(f"Error genérico: {e}")

try:
    inventario.obtener_producto("999") # Prueba Producto No Encontrado
except ProductoNoEncontrado as e:
    print(f"Error capturado (Producto No Encontrado): {e}")


print("¿Completado? [Sí/No]: SÍ")


# ===========================================================================
# Reflexión Final
# ===========================================================================
print("\n" + "=" * 70)
print(" REFLEXIÓN")
print("=" * 70 + "\n")

print("Después de completar estos ejercicios, reflexiona:")
print()
print("1. ¿Qué tipos de excepciones usaste más frecuentemente?")
print("   R: ValueError (para datos lógicos incorrectos: edad negativa, monto cero),")
print("      TypeError (para tipos de datos inesperados: string en lugar de int), y")
print("      KeyError/FileNotFoundError (para problemas de acceso a recursos/diccionarios).")
print("2. ¿Cuándo decidiste crear excepciones personalizadas?")
print("   R: Cuando la excepción estándar de Python no describía con suficiente precisión el error de dominio (negocio).")
print("      Por ejemplo, SaldoInsuficienteError es más descriptivo que un simple ValueError para una transacción bancaria.")
print("3. ¿Qué patrón de manejo de excepciones te pareció más útil?")
print("   R: El patrón de 'Registrar y Re-lanzar' (Ejercicio 7), porque permite que una función de bajo nivel registre el error")
print("      para depuración, mientras que una función de alto nivel decide cómo notificar al usuario o recuperarse.")
print("4. ¿Cómo ayuda el manejo de excepciones a la experiencia del usuario?")
print("   R: Proporcionando mensajes de error específicos y amigables (ej: 'El archivo no existe' vs. 'Ocurrió un error').")
print("      También asegura que el programa no se detenga por errores esperables (Ejercicio 6), maximizando el trabajo realizado.")
print("5. ¿Qué errores comunes evitaste con el manejo apropiado?")
print("   R: Evité tragar errores (except desnudo/pass), lo cual habría ocultado bugs de programación, y evité usar except Exception")
print("      demasiado ampliamente, lo que habría resultado en mensajes de error vagos e inútiles.")
print()
print("Discute tus respuestas con un compañero o con el profesor.")
print()

print("=" * 70)
print(" ¡EJERCICIOS COMPLETADOS!")
print("=" * 70)
