#!/usr/bin/env python3
"""
MANEJO DE EXCEPCIONES - EJEMPLOS CONFUSOS - Versión Interactiva y Corregida
Este código demuestra errores y confusiones comunes con el manejo de excepciones en Python
y presenta soluciones robustas para cada uno de los problemas.
"""

import os
import time

def limpiar_pantalla():
    """Limpia la pantalla de la terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def esperar_enter():
    """Espera a que el usuario presione Enter para continuar"""
    input("\nPresiona Enter para continuar...")

def imprimir_encabezado_seccion(titulo):
    """Imprime un encabezado de sección formateado"""
    print("\n" + "=" * 70)
    print(f" {titulo}")
    print("=" * 70 + "\n")

# ===========================================================================
# Problema 1: Capturar todo con except desnudo
# ===========================================================================
def problema_bare_except():
    """Demuestra el problema con cláusulas except desnudas (bare except)"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 1: Capturando Todo con Except Desnudo")
    
    print("El problema: Capturar 'except:' sin especificar el tipo de excepción.")
    print("-" * 50)
    print("""
def dividir_malo(a, b):
    try:
        # ¿Qué pasa si hay un error de tipeo en el nombre de la variable?
        resultado = a / b
        # Si hubiera un error de tipeo aquí (ej: 'reultado' = a / b),
        # el 'except' lo capturaría silenciosamente.
        return resultado
    except:  # ¡Captura TODO! ¿Qué pasa si el usuario presiona Ctrl+C? -> Se captura (KeyboardInterrupt).
        print("Ocurrió un error (¡Mala práctica!)")
        return None
    """)
    
    print("\nVeamos qué sucede con el código malo:")
    
    def dividir_malo(a, b):
        try:
            # Simulación de error de programación (NameError)
            resultado = a / b
            return resultado
        except:
            print("Ocurrió un error (Bare except)")
            return None
    
    print("\nPrueba 1 (División por cero):")
    resultado = dividir_malo(10, 0)
    print(f"Resultado: {resultado}")
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------
    print("Respuesta a las preguntas: Capturando 'ZeroDivisionError' y 'TypeError', evitamos atrapar Ctrl+C (KeyboardInterrupt) y errores de programación (NameError) que deberían ser evidentes para la depuración.")
    
    def dividir_bueno(a, b):
        try:
            # Si aquí hay un error de tipeo (ej: 'reultado' = a / b),
            # NO será capturado, lo cual es CORRECTO, porque es un bug.
            return a / b
        except ZeroDivisionError:
            print("Error: El divisor es cero.")
            return None
        except TypeError:
            print("Error: Los argumentos deben ser números.")
            return None
    
    print("\nPrueba 2 (División por cero con código bueno):")
    resultado = dividir_bueno(10, 0)
    print(f"Resultado: {resultado}")

    print("\nPrueba 3 (TypeError con código bueno):")
    resultado = dividir_bueno(10, "dos")
    print(f"Resultado: {resultado}")
    
    print("\n BENEFICIO: Los errores de programación como NameError (tipeo) o SystemExit (Ctrl+C) ya NO son tragados por el manejador de excepciones, facilitando la depuración.")
    
    esperar_enter()

# ===========================================================================
# Problema 2: Capturar demasiado ampliamente
# ===========================================================================
def problema_except_amplio():
    """Demuestra el problema de capturar Exception demasiado ampliamente"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 2: Capturando Demasiado Ampliamente")
    
    print("El problema: Usar 'except Exception as e' cuando se pueden esperar errores específicos.")
    print("-" * 50)
    print("""
def procesar_archivo_malo(nombre_archivo, datos):
    try:
        # 1. Puede fallar en la conversión (ValueError)
        numeros = [int(x) for x in datos.split()] 
        # 2. Puede fallar en la división (ZeroDivisionError)
        promedio = sum(numeros) / len(numeros) 
        return promedio
    except Exception as e: # ¡Trata 1 y 2 de la misma forma!
        print(f"Error Genérico: {e}")
        return None
    """)
    
    print("\nVeamos el problema:")
    
    def procesar_archivo_malo(nombre_archivo, datos):
        try:
            # Simulamos diferentes operaciones
            numeros = [int(x) for x in datos.split()]
            promedio = sum(numeros) / len(numeros)
            return promedio
        except Exception as e:
            print(f"Error Genérico: {type(e).__name__} -> {e}")
            return None
    
    print("\nPrueba 1: Datos inválidos (ValueError esperado)")
    resultado = procesar_archivo_malo("test.txt", "10 abc 30")
    print(f"Resultado: {resultado}")
    
    print("\nPrueba 2: Lista vacía (ZeroDivisionError esperado)")
    resultado = procesar_archivo_malo("test.txt", "")
    print(f"Resultado: {resultado}")
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------
    print("Respuesta a las preguntas: Al distinguir los errores, podemos dar mensajes de usuario más precisos y aplicar lógica de recuperación diferente para cada caso.")
    
    def procesar_archivo_bueno(nombre_archivo, datos):
        try:
            numeros = [int(x) for x in datos.split()]
            promedio = sum(numeros) / len(numeros)
            return promedio
        except ValueError as e:
            # Manejo específico para el formato de datos
            print(f"Error de Datos (ValueError): Se encontró un valor no numérico. {e}")
            return None
        except ZeroDivisionError as e:
            # Manejo específico para la lógica (archivo vacío)
            print(f"Error de Lógica (ZeroDivisionError): La fuente de datos está vacía y no se puede calcular el promedio. {e}")
            return None
        except Exception as e:
            # Para errores no previstos (p. ej., problemas de memoria)
            print(f"Error Inesperado (Fatal): {type(e).__name__}: {e}")
            return None

    print("\nPrueba 3: Datos inválidos (con código bueno)")
    resultado = procesar_archivo_bueno("test.txt", "10 xyz 30")
    print(f"Resultado: {resultado}")

    print("\nPrueba 4: Lista vacía (con código bueno)")
    resultado = procesar_archivo_bueno("test.txt", "")
    print(f"Resultado: {resultado}")
    
    print("\n BENEFICIO: Se proporcionan mensajes de error mucho más útiles y se puede responder con acciones específicas (p. ej., pedir al usuario que corrija el formato vs. avisar que el archivo está vacío).")
    
    esperar_enter()

# ===========================================================================
# Problema 3: Ignorar errores silenciosamente
# ===========================================================================
def problema_ignorar_errores():
    """Demuestra el peligro de ignorar errores silenciosamente (pass)"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 3: Ignorando Errores Silenciosamente")
    
    print("El problema: Usar 'pass' dentro de 'except' sin proporcionar feedback o registrar el error.")
    print("-" * 50)
    print("""
def guardar_config_malo(config, simular_error=False):
    try:
        # Simulación de operación de guardado que falla por permisos (IOError)
        if simular_error:
            raise IOError("No hay permisos de escritura")
        print(f"  [Guardando] {config}")
        return True
    except:
        pass  # ¡Silencio total! ¡Nunca sabremos qué salió mal!

# ¿El usuario sabe si guardó correctamente? NO.
# ¿Cómo depurarías esto si falla? Es MUY difícil.
    """)
    
    print("\nSimulemos el escenario (Enfoque Malo):")
    
    def guardar_config_malo(config, simular_error=False):
        try:
            if simular_error:
                raise IOError("No hay permisos de escritura")
            print(f"    [Guardando OK] {config}")
            return True
        except:
            pass
            return False
    
    print("\nPrueba 1: Guardado exitoso")
    estado1 = guardar_config_malo({"tema": "oscuro"}, False)
    print(f"Función terminó, estado retornado: {estado1}")
    
    print("\nPrueba 2: Guardado fallido (error simulado)")
    estado2 = guardar_config_malo({"tema": "oscuro"}, True)
    print(f"Función terminó, estado retornado: {estado2}")
    print("El usuario no recibió NINGÚN mensaje de error, solo un resultado 'False'.")
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------
    print("Respuesta a las preguntas: Cuando falla el guardado, se debe informar al usuario (o al menos al log) y la función debe retornar un estado de fallo claro. Esto permite saber que el guardado falló.")
    
    def guardar_config_bueno(config, simular_error=False):
        try:
            if simular_error:
                raise IOError("No hay permisos de escritura")
            print(f"    [Guardando OK] Configuración guardada correctamente.")
            return True
        except IOError as e:
            # Registramos el error y proporcionamos feedback
            print(f"    [FALLO DE ESCRITURA] No se pudo guardar la configuración. Razón: {e}")
            # Aquí iría un log.error(f"Fallo al guardar: {e}")
            return False 
        except Exception as e:
            # Para errores inesperados, siempre se debe registrar
            print(f"    [FALLO FATAL] Error inesperado: {type(e).__name__}: {e}")
            return False

    print("\nPrueba 3: Guardado fallido (con código bueno)")
    estado3 = guardar_config_bueno({"tema": "claro"}, True)
    print(f"Función terminó, estado retornado: {estado3}")
    
    print("\n BENEFICIO: El usuario y el sistema reciben feedback inmediato sobre el fallo, cumpliendo con el principio 'fail fast' (fallar rápido).")
    
    esperar_enter()

# ===========================================================================
# Problema 4: Confusión con else y finally
# ===========================================================================
def problema_else_finally():
    """Demuestra confusión común con else y finally"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 4: Confusión con Else y Finally")
    
    print("El problema: Confundir las condiciones de ejecución de 'else' y 'finally'.")
    print("-" * 50)
    print("""
def operacion_confusa(tiene_error):
    try:
        # ...
    except ValueError:
        print("Manejando error")
    else:
        print("Esto se ejecuta...")  # ¿Cuándo? -> SOLO si el try no lanza excepción.
    finally:
        print("Esto siempre se ejecuta...")  # ¿Cuándo? -> SIEMPRE, incluso si hay un 'return' o excepción sin manejar.
    """)
    
    print("\nVeamos la ejecución (Solución por demostración):")
    
    def operacion_confusa(tiene_error):
        print(f"\n[Ejecutando con tiene_error={tiene_error}]")
        try:
            print("    1. En el bloque try")
            if tiene_error:
                raise ValueError("Error simulado")
            print("    2. Try completado sin error")
        except ValueError:
            print("    2. En el bloque except (Se ejecuta SOLO si hubo un error manejado)")
        else:
            # Bloque else: Se ejecuta SI y SOLO SI el bloque try finaliza SIN lanzar una excepción.
            print("    3. En el bloque else (¡Solo si try fue exitoso!)") 
        finally:
            # Bloque finally: Se ejecuta SIEMPRE, haya o no excepción. Ideal para limpieza.
            print("    4. En el bloque finally (¡Siempre se ejecuta!)")
    
    print("\nCaso 1: Sin error (Try -> Else -> Finally)")
    operacion_confusa(False)
    
    print("\nCaso 2: Con error (Try -> Except -> Finally)")
    operacion_confusa(True)
    
    print("\n❌ CONFUSIONES COMUNES y ✅ CLARIFICACIÓN:")
    print("- 'else' se ejecuta si el 'try' se completó exitosamente.")
    print("- 'finally' se ejecuta siempre, incluso si hay un 'return' o un 'break' dentro de 'try' o 'except'.")
    
    print("\n🤔 PREGUNTAS PARA PENSAR:")
    print("1. ¿En qué se diferencia else de finally? R: Else es para el código de éxito; finally para el código de limpieza (cierre de archivos, liberación de recursos).")
    print("2. ¿Qué pasa si hay un return en try? R: El código del finally se ejecuta antes de que se complete el return.")
    
    esperar_enter()

# ===========================================================================
# Problema 5: Uso incorrecto de raise
# ===========================================================================
def problema_raise_incorrecto():
    """Demuestra errores comunes al usar raise"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 5: Uso Incorrecto de Raise")
    
    print("El problema: Usar excepciones genéricas, mensajes inútiles, o tipos incorrectos.")
    print("-" * 50)
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------  
    # Solución A: Usar ValueError en lugar de Exception genérico
    def validar_edad_bueno(edad):
        if edad < 0:
            raise ValueError(f"La edad proporcionada ({edad}) no puede ser negativa.")
        return edad

    # Solución B: Mensaje descriptivo
    def dividir_bueno(a, b):
        if b == 0:
            raise ValueError("División por cero no permitida. El divisor debe ser diferente de cero.")
        return a / b

    # Solución C: Usar TypeError o una excepción de contexto apropiada
    def abrir_archivo_bueno(nombre):
        if not isinstance(nombre, str):
            raise TypeError(f"El nombre del archivo debe ser una cadena de texto, no {type(nombre).__name__}.")
        if not nombre:
            raise ValueError("El nombre del archivo no puede estar vacío.")
        # Simulación de la apertura que puede fallar con FileNotFoundError
        # raise FileNotFoundError(f"Archivo '{nombre}' no encontrado.")
    
    print("\nPrueba A (Genérica corregida - ValueError):")
    try:
        validar_edad_bueno(-5)
    except ValueError as e:
        print(f"    Capturado correctamente: {type(e).__name__}: {e}")
    
    print("\nPrueba B (Mensaje vago corregido):")
    try:
        dividir_bueno(10, 0)
    except ValueError as e:
        print(f"    Capturado: {e}")
        print("    ¡El mensaje es claro y describe la causa!")
    
    print("\nPrueba C (Tipo corregido - TypeError):")
    try:
        abrir_archivo_bueno(12345)
    except TypeError as e:
        print(f"    Capturado correctamente: {type(e).__name__}: {e}")
    
    print("\n BENEFICIO: El llamador sabe EXACTAMENTE qué excepción buscar y por qué ocurrió, lo que hace que el código sea predecible y fácil de mantener.")
    
    esperar_enter()

# ===========================================================================
# Problema 6: No re-lanzar excepciones apropiadamente
# ===========================================================================
def problema_no_relanzar():
    """Demuestra cuándo y cómo re-lanzar excepciones (raise sin argumentos)"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 6: No Re-lanzar Apropiadamente")
    
    print("El problema: Consumir (tragar) un error que debería ser manejado por un nivel superior.")
    print("-" * 50)
    
    def enfoque_malo():
        print("\nEnfoque Malo: Tragar el error y retornar None")
        try:
            print("    1. Intentando operación crítica...")
            raise ValueError("Fallo en la validación de datos")
        except ValueError as e:
            print(f"    2. Error capturado LOCALMENTE: {e}") 
            print("    3. Retornando None. ¡El llamador no sabe que fue un ValueError!")
            return None
    
    def enfoque_llamador_malo():
        resultado = enfoque_malo()
        if resultado is None:
            print("Llamador Malo: La función interna falló, pero no sé por qué. Asumo que está bien.")
        else:
            print(f"Llamador Malo: Resultado {resultado}")

    print("\n--- Ejecución del Enfoque Malo (Problema de ambigüedad) ---")
    enfoque_llamador_malo()
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------
    print("Respuesta a las preguntas: Re-lanzar (usando solo 'raise') conserva el error original y permite que la capa superior decida cómo manejar la falla. Esto permite que la función interna registre, pero no oculte, el problema.")
    
    def enfoque_mejor():
        print("\nEnfoque Mejor: Registrar y re-lanzar ('raise')")
        try:
            print("    1. Intentando operación crítica...")
            raise ValueError("Fallo en la validación de datos")
        except ValueError as e:
            # Aquí iría el registro del error (log.error)
            print(f"    2. Error capturado LOCALMENTE: {e} (Registrado para depuración)")
            print("    3. Re-lanzando para que el llamador pueda reaccionar.")
            raise  # Re-lanza la misma excepción, manteniendo el traceback
    
    print("\n--- Ejecución del Enfoque Mejor (Llamador maneja la falla) ---")
    try:
        enfoque_mejor()
    except ValueError:
        print("Llamador Bueno: ¡El ValueError ha llegado! Ahora puedo detener el proceso o informarle al usuario.")
    
    print("\n BENEFICIO: La función interna registra (para el desarrollador), y la función externa maneja (para el usuario o la lógica del programa), separando preocupaciones.")
    
    esperar_enter()

# ===========================================================================
# Problema 7: Manejo de excepciones en bucles
# ===========================================================================
def problema_excepciones_en_bucles():
    """Demuestra problemas comunes con excepciones en bucles"""
    limpiar_pantalla()
    imprimir_encabezado_seccion("PROBLEMA 7: Excepciones en Bucles")
    
    print("El problema: No saber si envolver el bucle completo o la operación individual.")
    print("-" * 50)
    
    elementos = ["10", "20", "abc", "40", "xyz"]
    
    print("\nEnfoque 1: Sin manejo o Try/Except en el bucle completo (se rompe)")
    print("Un solo error detiene el procesamiento de toda la lista.")
    
    def procesar_lista_malo(elementos):
        resultados = []
        try:
            for elem in elementos:
                resultado = int(elem) * 2
                resultados.append(resultado)
                print(f"    ✓ Procesado: {elem} -> {resultado}")
            return resultados
        except ValueError as e:
            # Se rompe en "abc" y el resto de la lista ("40", "xyz") se pierde
            print(f"    ✗ Error fatal en '{elem}': {e}")
            print(f"    Se detuvo el procesamiento de la lista.")
            return resultados

    resultados_malos = procesar_lista_malo(elementos)
    print(f"Elementos procesados antes de fallar: {resultados_malos}")
    
    # -----------------------------------------------------------------------
    # SOLUCIÓN
    # -----------------------------------------------------------------------
    print("Respuesta a las preguntas: Si se espera que fallen elementos individuales, se debe usar try/except dentro del bucle para que el proceso continúe. Un error NO debería detener todo el proceso.")
    
    def procesar_lista_bueno(elementos):
        resultados = []
        errores = []
        for elem in elementos:
            try:
                # El manejo de errores está aquí
                resultado = int(elem) * 2
                resultados.append(resultado)
                print(f"    ✓ Procesado: {elem} -> {resultado}")
            except ValueError as e:
                # El error se registra, pero el bucle continúa
                errores.append((elem, str(e)))
                print(f"    ✗ Saltado: {elem} (error: {e})")
        
        return resultados, errores

    resultados_buenos, errores_buenos = procesar_lista_bueno(elementos)
    
    print(f"\nResultados exitosos: {resultados_buenos}")
    print(f"Errores (reportados): {errores_buenos}")
    
    print("\n BENEFICIO: La función maximiza el trabajo realizado, procesando los elementos válidos y devolviendo un informe completo de lo que falló, lo que es esencial para tareas por lotes.")
    
    esperar_enter()

# ===========================================================================
# Menú Principal
# ===========================================================================
def menu_principal():
    """Muestra el menú principal y maneja la navegación"""
    while True:
        limpiar_pantalla()
        imprimir_encabezado_seccion("EJEMPLOS CONFUSOS DE MANEJO DE EXCEPCIONES (CORREGIDOS)")
        
        print("Selecciona un problema para explorar:\n")
        print("1. Except desnudo (bare except)")
        print("2. Capturar demasiado ampliamente")
        print("3. Ignorar errores silenciosamente")
        print("4. Confusión con else y finally")
        print("5. Uso incorrecto de raise")
        print("6. No re-lanzar apropiadamente")
        print("7. Excepciones en bucles")
        print("\n0. Salir")
        
        try:
            opcion = input("\nElige una opción (0-7): ")
            
            if opcion == '0':
                limpiar_pantalla()
                print("\n" + "=" * 70)
                print(" ¡Gracias por explorar el manejo de excepciones!")
                print("=" * 70 + "\n")
                break
            elif opcion == '1':
                problema_bare_except()
            elif opcion == '2':
                problema_except_amplio()
            elif opcion == '3':
                problema_ignorar_errores()
            elif opcion == '4':
                problema_else_finally()
            elif opcion == '5':
                problema_raise_incorrecto()
            elif opcion == '6':
                problema_no_relanzar()
            elif opcion == '7':
                problema_excepciones_en_bucles()
            else:
                print("\n❌ Opción inválida. Presiona Enter para intentar de nuevo...")
                esperar_enter()
            
        except KeyboardInterrupt:
            print("\n\n¡Interrumpido por el usuario! Saliendo...")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            esperar_enter()

# ===========================================================================
# Punto de entrada
# ===========================================================================
if __name__ == "__main__":
    menu_principal()
