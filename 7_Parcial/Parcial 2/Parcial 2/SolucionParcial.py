import math
import string
from collections import Counter # Para Ejercicio 5

# --- EJERCICIO 1: Calculadora Científica ---

def calculadora_cientifica(operacion, a, b):
    """
    Realiza operaciones científicas validando tipos y divisiones por cero.
    """
    # 1. Validación de tipos
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Los parámetros 'a' y 'b' deben ser numéricos (int o float).")

    # 2. Implementación de operaciones
    result = 0.0
    
    if operacion == "suma":
        result = a + b
    elif operacion == "resta":
        result = a - b
    elif operacion == "multiplicacion":
        result = a * b
    elif operacion == "division":
        # 3. Manejo de ZeroDivisionError
        if b == 0:
            raise ZeroDivisionError("Error: No se puede dividir por cero.")
        result = a / b
    elif operacion == "potencia":
        result = a ** b
    elif operacion == "modulo":
        # 3. Manejo de ZeroDivisionError (Módulo)
        if b == 0:
            raise ZeroDivisionError("Error: No se puede calcular el módulo por cero.")
        result = a % b
    else:
        # 3. Manejo de ValueError (Operación inválida)
        raise ValueError(f"Operación '{operacion}' no válida o no soportada.")

    # 4. Formato de resultado
    return round(result, 2)

# --- EJERCICIO 2: Validador de Password ---

class ValidadorPassword:
    
    # Definimos los caracteres especiales válidos
    CARACTERES_ESPECIALES = "!@#$%^&*()_+-=[]{}|;:',.<>?"
    
    def __init__(self, min_longitud=8, requiere_mayuscula=True, 
                 requiere_minuscula=True, requiere_numero=True, 
                 requiere_especial=True):
        """Inicializar parámetros de validación"""
        self.min_longitud = min_longitud
        self.requiere_mayuscula = requiere_mayuscula
        self.requiere_minuscula = requiere_minuscula
        self.requiere_numero = requiere_numero
        self.requiere_especial = requiere_especial

    def validar(self, password):
        """
        Valida password según las reglas configuradas.
        Retorna: (bool, list) - (es_valido, lista_de_errores)
        """
        errores = []
        
        # 1. Validación de longitud
        if len(password) < self.min_longitud:
            errores.append('Longitud mínima no cumplida')
        
        # 2. Validación de mayúscula
        if self.requiere_mayuscula and not any(c.isupper() for c in password):
            errores.append('Falta mayúscula')
            
        # 3. Validación de minúscula
        if self.requiere_minuscula and not any(c.islower() for c in password):
            errores.append('Falta minúscula')
            
        # 4. Validación de número
        if self.requiere_numero and not any(c.isdigit() for c in password):
            errores.append('Falta número')
            
        # 5. Validación de caracter especial
        if self.requiere_especial and not any(c in self.CARACTERES_ESPECIALES for c in password):
            errores.append('Falta caracter especial')

        es_valido = len(errores) == 0
        return (es_valido, errores)

    def es_fuerte(self, password):
        """
        Retorna True si el password tiene al menos 12 caracteres,
        contiene mayúsculas, minúsculas, números y caracteres especiales.
        """
        if len(password) < 12:
            return False
        
        tiene_mayuscula = any(c.isupper() for c in password)
        tiene_minuscula = any(c.islower() for c in password)
        tiene_numero = any(c.isdigit() for c in password)
        tiene_especial = any(c in self.CARACTERES_ESPECIALES for c in password)
        
        return all([tiene_mayuscula, tiene_minuscula, tiene_numero, tiene_especial])

# --- EJERCICIO 3: Gestor de Inventario ---

class GestorInventario:
    def __init__(self):
        """
        Inicializa el inventario como un diccionario.
        """
        self.inventario = {}

    def agregar_producto(self, codigo, nombre, precio, cantidad, categoria):
        """Agrega producto. Lanza ValueError si código ya existe."""
        if codigo in self.inventario:
            raise ValueError(f"Error: El producto con código '{codigo}' ya existe.")
        
        self.inventario[codigo] = {
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad,
            'categoria': categoria
        }

    def actualizar_stock(self, codigo, cantidad_cambio):
        """
        Actualiza stock (positivo=añade, negativo=reduce).
        Lanza ValueError si producto no existe.
        Lanza ValueError si stock resultante sería negativo.
        """
        if codigo not in self.inventario:
            raise ValueError(f"Error: El producto con código '{codigo}' no existe.")
        
        stock_actual = self.inventario[codigo]['cantidad']
        nuevo_stock = stock_actual + cantidad_cambio
        
        if nuevo_stock < 0:
            raise ValueError(f"Error: Stock negativo. El producto '{codigo}' solo tiene {stock_actual} unidades.")
            
        self.inventario[codigo]['cantidad'] = nuevo_stock

    def buscar_por_categoria(self, categoria):
        """Retorna lista de tuplas (codigo, nombre, precio) de la categoría."""
        return [
            (codigo, detalles['nombre'], detalles['precio'])
            for codigo, detalles in self.inventario.items()
            if detalles['categoria'] == categoria
        ]

    def productos_bajo_stock(self, limite=10):
        """Retorna diccionario {codigo: cantidad} de productos bajo el límite."""
        return {
            codigo: detalles['cantidad']
            for codigo, detalles in self.inventario.items()
            if detalles['cantidad'] < limite
        }

    def valor_total_inventario(self):
        """Retorna el valor total del inventario (precio * cantidad de todos)."""
        return sum(
            detalles['precio'] * detalles['cantidad']
            for detalles in self.inventario.values()
        )

    def top_productos(self, n=5):
        """
        Retorna lista de tuplas (codigo, valor_total) de los N productos
        con mayor valor en inventario, ordenados descendentemente.
        """
        valores_productos = []
        for codigo, detalles in self.inventario.items():
            valor_total = detalles['precio'] * detalles['cantidad']
            valores_productos.append((codigo, valor_total))
            
        valores_ordenados = sorted(
            valores_productos, 
            key=lambda item: item[1], 
            reverse=True
        )
        
        return valores_ordenados[:n]

# --- EJERCICIO 4: Calendario ---

def es_bisiesto(anio):
    """
    Retorna True si el año es bisiesto.
    """
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

def dias_en_mes(mes, anio):
    """
    Retorna el número de días en el mes (1-12).
    Considera años bisiestos para febrero.
    Lanza ValueError si mes es inválido.
    """
    if not 1 <= mes <= 12:
        raise ValueError(f"Mes inválido: {mes}. Debe estar entre 1 y 12.")
        
    dias_por_mes = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    if mes == 2:
        return 29 if es_bisiesto(anio) else 28
    else:
        return dias_por_mes[mes]

def generar_calendario(mes, anio, dia_inicio=0):
    """
    Genera una representación string del calendario del mes.
    dia_inicio: 0=Lunes, 1=Martes, ..., 6=Domingo
    """
    try:
        total_dias = dias_en_mes(mes, anio)
    except ValueError:
        return "Error: Mes o año inválido."

    calendario_str = "Lu Ma Mi Ju Vi Sa Do\n"
    
    # Relleno inicial (padding)
    calendario_str += "   " * dia_inicio
    
    dia_semana_actual = dia_inicio
    
    # Bucle para llenar los días
    for dia in range(1, total_dias + 1):
        calendario_str += f"{dia: >2} "
        dia_semana_actual += 1
        
        if dia_semana_actual == 7:
            calendario_str += "\n"
            dia_semana_actual = 0 # Reiniciamos a Lunes
            
    return calendario_str.strip()

# --- EJERCICIO 5: Estructuras de Repetición ---

def analizar_ventas(ventas):
    """
    Analiza lista de diccionarios de ventas.
    """
    if not ventas:
        return {
            'total_ventas': 0.0,
            'promedio_por_venta': 0.0,
            'producto_mas_vendido': None,
            'venta_mayor': {},
            'total_descuentos': 0.0
        }

    total_ventas = 0.0
    total_descuentos = 0.0
    cantidad_por_producto = {}
    
    venta_mayor_valor = -1.0
    venta_mayor_dict = {}

    for venta in ventas:
        precio_total = venta['cantidad'] * venta['precio']
        descuento_aplicado = precio_total * venta['descuento']
        valor_final_venta = precio_total - descuento_aplicado
        
        total_ventas += valor_final_venta
        total_descuentos += descuento_aplicado
        
        if valor_final_venta > venta_mayor_valor:
            venta_mayor_valor = valor_final_venta
            venta_mayor_dict = venta
            
        prod = venta['producto']
        cantidad_por_producto[prod] = cantidad_por_producto.get(prod, 0) + venta['cantidad']

    promedio_por_venta = total_ventas / len(ventas)
    
    producto_mas_vendido = max(
        cantidad_por_producto, 
        key=cantidad_por_producto.get
    )

    return {
        'total_ventas': round(total_ventas, 2),
        'promedio_por_venta': round(promedio_por_venta, 2),
        'producto_mas_vendido': producto_mas_vendido,
        'venta_mayor': venta_mayor_dict,
        'total_descuentos': round(total_descuentos, 2)
    }

def encontrar_patrones(numeros):
    """
    Encuentra patrones en lista de números.
    """
    if not numeros:
        return {
            'secuencias_ascendentes': 0, 'secuencias_descendentes': 0,
            'longitud_max_ascendente': 0, 'longitud_max_descendente': 0,
            'numeros_repetidos': {}
        }
        
    sec_asc, sec_desc = 0, 0
    long_max_asc, long_max_desc = 1, 1
    curr_asc, curr_desc = 1, 1
    estado_actual = 0 # 0=inicio, 1=asc, 2=desc
    
    for i in range(1, len(numeros)):
        if numeros[i] > numeros[i-1]: # Creciente
            if estado_actual != 1:
                sec_asc += 1
                curr_asc = 1
            estado_actual = 1
            curr_asc += 1
            curr_desc = 1
            long_max_asc = max(long_max_asc, curr_asc)
            
        elif numeros[i] < numeros[i-1]: # Decreciente
            if estado_actual != 2:
                sec_desc += 1
                curr_desc = 1
            estado_actual = 2
            curr_desc += 1
            curr_asc = 1
            long_max_desc = max(long_max_desc, curr_desc)
            
        else: # Iguales
            estado_actual = 0
            curr_asc = 1
            curr_desc = 1
            
    conteo = Counter(numeros)
    numeros_repetidos = {num: cant for num, cant in conteo.items() if cant > 1}
    
    return {
        'secuencias_ascendentes': sec_asc,
        'secuencias_descendentes': sec_desc,
        'longitud_max_ascendente': long_max_asc,
        'longitud_max_descendente': long_max_desc,
        'numeros_repetidos': numeros_repetidos
    }


def simular_crecimiento(principal, tasa_anual, anios, aporte_anual=0):
    """
    Simula crecimiento de inversión con interés compuesto.
    """
    resultados = []
    balance_actual = principal
    
    for i in range(1, anios + 1):
        
        if i > 1:
            balance_actual += aporte_anual
            
        interes_ganado = balance_actual * tasa_anual
        balance_actual += interes_ganado
        
        resultados.append({
            'anio': i,
            'balance': round(balance_actual, 2),
            'interes_ganado': round(interes_ganado, 2)
        })
        
    return resultados

# --- BLOQUE DE PRUEBAS (OPCIONAL) ---

if __name__ == "__main__":
    
    print("--- EJERCICIO 1: Calculadora ---")
    print(f"division(10, 3):   {calculadora_cientifica('division', 10, 3)}")
    print(f"potencia(2, 8):  {calculadora_cientifica('potencia', 2, 8)}")
    try:
        calculadora_cientifica("division", 10, 0)
    except ZeroDivisionError as e:
        print(f"division(10, 0): {e}")
    try:
        calculadora_cientifica("raiz", 4, 2)
    except ValueError as e:
        print(f"raiz(4, 2):    {e}")
    try:
        calculadora_cientifica("suma", "10", 2)
    except TypeError as e:
        print(f"suma('10', 2): {e}")

    print("\n--- EJERCICIO 2: Validador Password ---")
    validador_default = ValidadorPassword(min_longitud=8)
    print(f"validar('Abc123!'):    {validador_default.validar('Abc123!')}")
    print(f"validar('Abc123!@'):   {validador_default.validar('Abc123!@')}")
    print(f"validar('abcdefgh'):   {validador_default.validar('abcdefgh')}")
    print(f"es_fuerte('Abc123!@#$Xyz'): {validador_default.es_fuerte('Abc123!@#$Xyz')}")

    print("\n--- EJERCICIO 3: Gestor Inventario ---")
    inv = GestorInventario()
    inv.agregar_producto("P001", "Laptop", 1200.00, 15, "Electrónica")
    inv.agregar_producto("P002", "Mouse", 25.50, 5, "Accesorios")
    inv.agregar_producto("P003", "Teclado", 85.00, 8, "Accesorios")
    inv.actualizar_stock("P001", -3)
    print(f"Bajo stock (10): {inv.productos_bajo_stock(10)}")
    print(f"Categoría 'Accesorios': {inv.buscar_por_categoria('Accesorios')}")
    print(f"Valor total inventario: {inv.valor_total_inventario()}")
    print(f"Top 2 productos: {inv.top_productos(2)}")
    try:
        inv.actualizar_stock("P002", -10)
    except ValueError as e:
        print(f"Error stock P002: {e}")

    print("\n--- EJERCICIO 4: Calendario ---")
    print(f"es_bisiesto(2024): {es_bisiesto(2024)}")
    print(f"es_bisiesto(2100): {es_bisiesto(2100)}")
    print(f"dias_en_mes(2, 2024): {dias_en_mes(2, 2024)}")
    print("Calendario (Ene 2024, inicia Lunes=0):")
    print(generar_calendario(1, 2024, 0))

    print("\n--- EJERCICIO 5: Estructuras de Repetición ---")
    ventas_ejemplo = [
        {'producto': 'Laptop', 'cantidad': 2, 'precio': 1000, 'descuento': 0.1},
        {'producto': 'Mouse', 'cantidad': 10, 'precio': 20, 'descuento': 0.0},
        {'producto': 'Laptop', 'cantidad': 3, 'precio': 1000, 'descuento': 0.15}
    ]
    print(f"Análisis de ventas:\n{analizar_ventas(ventas_ejemplo)}")
    
    numeros_ejemplo = [1, 2, 3, 2, 1, 2, 3, 4, 5, 3, 3, 3]
    print(f"\nAnálisis de patrones [1, 2, 3, 2, 1, ...]:\n{encontrar_patrones(numeros_ejemplo)}")
    
    print(f"\nSimulación de crecimiento (1000, 0.05, 5a, 100/año):")
    simulacion = simular_crecimiento(1000, 0.05, 5, 100)
    for anio in simulacion:
        print(f"  {anio}")