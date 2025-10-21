#!/usr/bin/env python3
"""
sistema_restaurante.py
Implementación completa del Sistema de Gestión de Restaurante.

Incluye:
- Excepciones personalizadas
- Clase SistemaRestaurante con gestión de menú, mesas, pedidos y reportes
- Docstrings y comentarios explicativos en lógica compleja
"""
from datetime import datetime, time
from collections import Counter

# -------------------- Excepciones personalizadas --------------------
class ErrorRestaurante(Exception):
    """Excepción base para el sistema de restaurante."""
    pass

class PlatoNoEncontrado(ErrorRestaurante):
    """Se lanza cuando un plato no existe en el menú."""
    def __init__(self, codigo_plato):
        self.codigo_plato = codigo_plato
        super().__init__(f"Plato con código '{codigo_plato}' no encontrado en el menú")

class MesaNoDisponible(ErrorRestaurante):
    """Se lanza cuando la mesa está ocupada o reservada en el horario solicitado."""
    def __init__(self, numero_mesa, hora_disponible):
        self.numero_mesa = numero_mesa
        self.hora_disponible = hora_disponible
        super().__init__(f"Mesa {numero_mesa} no disponible. Disponible a las {hora_disponible}")

class CapacidadExcedida(ErrorRestaurante):
    """Se lanza cuando la cantidad de comensales excede la capacidad de la mesa."""
    def __init__(self, numero_mesa, capacidad, comensales):
        self.numero_mesa = numero_mesa
        self.capacidad = capacidad
        self.comensales = comensales
        super().__init__(f"Mesa {numero_mesa} tiene capacidad para {capacidad}, se solicitaron {comensales} lugares")

class PedidoInvalido(ErrorRestaurante):
    """Se lanza cuando hay problemas con el pedido (no existe, ya pagado, etc)."""
    def __init__(self, razon):
        self.razon = razon
        super().__init__(f"Pedido inválido: {razon}")

# -------------------- Clase SistemaRestaurante --------------------
class SistemaRestaurante:
    """
    Sistema de gestión de restaurante.

    Estructuras:
    - menu: {codigo: {'nombre','categoria','precio','disponible','vendidos'}}
    - mesas: {numero: {'capacidad','ocupada'(bool),'reservacion'(dict|None),'pedido_actual'(id|None)}}
    - pedidos: {id_pedido: {'mesa', 'items': {codigo: cantidad}, 'subtotal','propina','impuesto','total','hora','pagado'}}
    - ventas_dia: list of pedidos completados (ids)
    """
    def __init__(self, num_mesas=10, tasa_impuesto=0.16, propina_sugerida=0.15):
        self.menu = {}
        self.mesas = {}
        # inicializar mesas con capacidad por defecto 4 si no configuradas
        for i in range(1, num_mesas+1):
            self.mesas[i] = {'capacidad': 4, 'ocupada': False, 'reservacion': None, 'pedido_actual': None}
        self.pedidos = {}
        self.ventas_dia = []
        self.tasa_impuesto = float(tasa_impuesto)
        self.propina_sugerida = float(propina_sugerida)

        # Contadores para ids
        self._contador_pedidos = 0

    # -------------------- Auxiliares --------------------
    def _generar_id_pedido(self):
        """Genera ID único para pedidos: PED + contador + timestamp corto."""
        self._contador_pedidos += 1
        ts = datetime.now().strftime("%y%m%d%H%M%S")
        return f"PED{self._contador_pedidos:04d}{ts}"

    # -------------------- Gestión de menú --------------------
    def agregar_plato(self, codigo, nombre, categoria, precio):
        """
        Agrega un plato al menú con validaciones.
        Categorías permitidas: entrada, plato_fuerte, postre, bebida
        """
        if not codigo or not isinstance(codigo, str):
            raise ValueError("Código inválido.")
        if codigo in self.menu:
            raise KeyError(f"Código {codigo} ya existe en el menú.")
        if not nombre:
            raise ValueError("Nombre inválido.")
        if categoria not in ("entrada", "plato_fuerte", "postre", "bebida"):
            raise ValueError("Categoría inválida. Usar 'entrada','plato_fuerte','postre' o 'bebida'.")
        if not (isinstance(precio, (int,float)) and precio>0):
            raise ValueError("Precio debe ser mayor a 0.")

        self.menu[codigo] = {'nombre': nombre, 'categoria': categoria, 'precio': float(precio), 'disponible': True, 'vendidos': 0}

    def cambiar_disponibilidad(self, codigo, disponible):
        """Cambia disponibilidad de un plato; lanza PlatoNoEncontrado si no existe."""
        if codigo not in self.menu:
            raise PlatoNoEncontrado(codigo)
        self.menu[codigo]['disponible'] = bool(disponible)

    def buscar_platos(self, categoria=None, precio_max=None):
        """Retorna lista de platos que cumplen criterios y están disponibles."""
        resultados = []
        for codigo, info in self.menu.items():
            if not info.get('disponible', True):
                continue
            if categoria and info['categoria'] != categoria:
                continue
            if precio_max is not None and info['precio'] > precio_max:
                continue
            row = {'codigo': codigo, 'nombre': info['nombre'], 'categoria': info['categoria'], 'precio': info['precio']}
            resultados.append(row)
        return resultados

    # -------------------- Gestión de mesas --------------------
    def configurar_mesa(self, numero, capacidad):
        """Configura capacidad de una mesa. Validaciones: numero y capacidad."""
        if numero not in self.mesas:
            raise ValueError("Número de mesa fuera de rango.")
        if not (isinstance(capacidad, int) and 1 <= capacidad <= 12):
            raise ValueError("Capacidad debe estar entre 1 y 12.")
        self.mesas[numero]['capacidad'] = capacidad

    def reservar_mesa(self, numero, comensales, hora):
        """
        Reserva una mesa. hora en formato 'HH:MM' (validación simple).
        Si mesa ocupada -> MesaNoDisponible. Si comensales>capacidad -> CapacidadExcedida.
        Reserva almacena {'comensales':int,'hora':'HH:MM'}
        """
        if numero not in self.mesas:
            raise ValueError("Mesa no existe.")
        mesa = self.mesas[numero]
        # validar formato hora
        try:
            h,m = map(int, hora.split(":"))
            assert 0 <= h < 24 and 0 <= m < 60
        except Exception:
            raise ValueError("Formato de hora inválido (HH:MM).")

        if mesa['ocupada']:
            # Si está ocupada ahora, indicar hora disponible como 'después de servicio'
            raise MesaNoDisponible(numero, hora)
        if comensales > mesa['capacidad']:
            raise CapacidadExcedida(numero, mesa['capacidad'], comensales)

        # almacenar reservacion y marcar ocupada (simulamos que la reserva ocupa la mesa)
        mesa['reservacion'] = {'comensales': comensales, 'hora': hora}
        mesa['ocupada'] = True

    def liberar_mesa(self, numero):
        """Libera una mesa: elimina reservacion y pedido actual. Marca como no ocupada."""
        if numero not in self.mesas:
            raise ValueError("Mesa no existe.")
        mesa = self.mesas[numero]
        if not mesa['ocupada']:
            raise ValueError("Mesa no está ocupada.")
        # Si existía un pedido activo, marcamos como pagado/terminado
        pid = mesa.get('pedido_actual')
        if pid and pid in self.pedidos:
            pedido = self.pedidos[pid]
            if not pedido.get('pagado', False):
                # Si no se pagó, asumimos cobro en efectivo sin propina (podría ampliarse)
                self.pagar_pedido(pid, propina_porcentaje=0.0)
        mesa['ocupada'] = False
        mesa['reservacion'] = None
        mesa['pedido_actual'] = None

    def mesas_disponibles(self, comensales):
        """Devuelve lista de mesas con capacidad suficiente y no ocupadas."""
        disponibles = []
        for num, m in self.mesas.items():
            if not m['ocupada'] and m['capacidad'] >= comensales:
                disponibles.append(num)
        return disponibles

    # -------------------- Gestión de pedidos --------------------
    def crear_pedido(self, numero_mesa):
        """Crea nuevo pedido para mesa ocupada y sin pedido activo; devuelve id_pedido."""
        if numero_mesa not in self.mesas:
            raise ValueError("Mesa no existe.")
        mesa = self.mesas[numero_mesa]
        if not mesa['ocupada']:
            raise ValueError("Mesa no está ocupada.")
        if mesa.get('pedido_actual'):
            raise ValueError("Mesa ya tiene un pedido activo.")

        pid = self._generar_id_pedido()
        hora = datetime.now()
        self.pedidos[pid] = {'mesa': numero_mesa, 'items': {}, 'subtotal': 0.0, 'propina': 0.0, 'impuesto': 0.0, 'total': 0.0, 'hora': hora, 'pagado': False}
        mesa['pedido_actual'] = pid
        return pid

    def agregar_item(self, id_pedido, codigo_plato, cantidad=1):
        """Agrega ítem al pedido con validaciones."""
        if id_pedido not in self.pedidos:
            raise PedidoInvalido("Pedido no existe.")
        pedido = self.pedidos[id_pedido]
        if pedido.get('pagado', False):
            raise PedidoInvalido("Pedido ya pagado.")

        if codigo_plato not in self.menu:
            raise PlatoNoEncontrado(codigo_plato)
        plato = self.menu[codigo_plato]
        if not plato.get('disponible', True):
            raise ValueError("Plato no disponible actualmente.")
        if not (isinstance(cantidad, int) and cantidad > 0):
            raise ValueError("Cantidad debe ser entero positivo.")

        # Actualizar items y subtotal
        pedido['items'][codigo_plato] = pedido['items'].get(codigo_plato, 0) + cantidad
        pedido['subtotal'] = sum(self.menu[c]['precio'] * q for c,q in pedido['items'].items())

    def calcular_total(self, id_pedido, propina_porcentaje=None):
        """Calcula y devuelve subtotal, impuesto, propina y total del pedido."""
        if id_pedido not in self.pedidos:
            raise PedidoInvalido("Pedido no existe.")
        pedido = self.pedidos[id_pedido]
        subtotal = pedido.get('subtotal', 0.0)
        impuesto = subtotal * self.tasa_impuesto
        pct = self.propina_sugerida if propina_porcentaje is None else float(propina_porcentaje)
        propina = subtotal * pct
        total = subtotal + impuesto + propina
        # No guardamos aún; solo devolvemos
        return {'subtotal': round(subtotal,2), 'impuesto': round(impuesto,2), 'propina': round(propina,2), 'total': round(total,2)}

    def pagar_pedido(self, id_pedido, propina_porcentaje=None):
        """Procesa pago del pedido, actualiza estados y registra la venta."""
        if id_pedido not in self.pedidos:
            raise PedidoInvalido("Pedido no existe.")
        pedido = self.pedidos[id_pedido]
        if pedido.get('pagado', False):
            raise PedidoInvalido("Pedido ya pagado.")

        totales = self.calcular_total(id_pedido, propina_porcentaje=propina_porcentaje)
        pedido['subtotal'] = totales['subtotal']
        pedido['impuesto'] = totales['impuesto']
        pedido['propina'] = totales['propina']
        pedido['total'] = totales['total']
        pedido['pagado'] = True
        # actualizar contador vendidos por plato
        for codigo, cantidad in pedido['items'].items():
            if codigo in self.menu:
                self.menu[codigo]['vendidos'] += cantidad
        # agregar a ventas del dia
        self.ventas_dia.append(id_pedido)
        # liberar mesa asociada al pedido (pero dejar ocupada=False handled by liberar_mesa when called)
        return totales

    # -------------------- Reportes y estadísticas --------------------
    def platos_mas_vendidos(self, n=5):
        """Retorna los n platos más vendidos del día."""
        contador = Counter({c: info['vendidos'] for c,info in self.menu.items() if info.get('vendidos',0)>0})
        resultados = []
        for codigo, cantidad in contador.most_common(n):
            resultados.append((codigo, self.menu[codigo]['nombre'], cantidad))
        return resultados

    def ventas_por_categoria(self):
        """Suma ventas (subtotal) por categoría usando pedidos pagados del día."""
        tot_cat = {'entrada':0.0,'plato_fuerte':0.0,'postre':0.0,'bebida':0.0}
        for pid in self.ventas_dia:
            pedido = self.pedidos.get(pid)
            if not pedido:
                continue
            for codigo, cantidad in pedido['items'].items():
                info = self.menu.get(codigo)
                if not info:
                    continue
                tot_cat[info['categoria']] += info['precio'] * cantidad
        return {k: round(v,2) for k,v in tot_cat.items()}

    def reporte_ventas_dia(self):
        """Reporte agregando totales e identificando plato más vendido."""
        total_pedidos = len(self.ventas_dia)
        subtotal_ventas = sum(self.pedidos[pid]['subtotal'] for pid in self.ventas_dia)
        total_impuestos = sum(self.pedidos[pid]['impuesto'] for pid in self.ventas_dia)
        total_propinas = sum(self.pedidos[pid]['propina'] for pid in self.ventas_dia)
        total_ingresos = sum(self.pedidos[pid]['total'] for pid in self.ventas_dia)
        ticket_promedio = round(total_ingresos / total_pedidos,2) if total_pedidos>0 else 0.0
        platos = self.platos_mas_vendidos(1)
        plato_mas = platos[0][1] if platos else None

        return {
            'total_pedidos': total_pedidos,
            'subtotal_ventas': round(subtotal_ventas,2),
            'total_impuestos': round(total_impuestos,2),
            'total_propinas': round(total_propinas,2),
            'total_ingresos': round(total_ingresos,2),
            'ticket_promedio': ticket_promedio,
            'plato_mas_vendido': plato_mas
        }

    def estado_restaurante(self):
        """Estado actual: mesas ocupadas/disponibles, pedidos activos y completados hoy."""
        mesas_ocupadas = sum(1 for m in self.mesas.values() if m['ocupada'])
        mesas_disponibles = sum(1 for m in self.mesas.values() if not m['ocupada'])
        pedidos_activos = sum(1 for p in self.pedidos.values() if not p.get('pagado',False))
        pedidos_completados = len(self.ventas_dia)
        return {'mesas_ocupadas':mesas_ocupadas,'mesas_disponibles':mesas_disponibles,'pedidos_activos':pedidos_activos,'pedidos_completados_hoy':pedidos_completados}

    # -------------------- Importar / Exportar --------------------
    def exportar_menu(self, archivo='menu.txt'):
        """Exporta menú a archivo con formato Codigo|Nombre|Categoria|Precio|Disponible"""
        try:
            with open(archivo,'w',encoding='utf-8') as f:
                for codigo, info in self.menu.items():
                    f.write(f"{codigo}|{info['nombre']}|{info['categoria']}|{info['precio']}|{info.get('disponible',True)}\n")
        except IOError as e:
            print(f"Error al exportar menú: {e}")
            raise

    def importar_menu(self, archivo='menu.txt'):
        """Importa menú desde archivo y devuelve {'exitosos', 'errores'}."""
        exitosos = 0
        errores = []
        try:
            with open(archivo,'r',encoding='utf-8') as f:
                for num,line in enumerate(f, start=1):
                    line = line.strip()
                    if not line:
                        continue
                    partes = line.split('|')
                    if len(partes) != 5:
                        errores.append((num, "Formato incorrecto (5 campos)"))
                        continue
                    try:
                        codigo = partes[0].strip()
                        nombre = partes[1].strip()
                        categoria = partes[2].strip()
                        precio = float(partes[3].strip())
                        disponible = partes[4].strip().lower() in ('true','1','yes','si')
                        if codigo in self.menu:
                            errores.append((num, f"Codigo {codigo} ya existe, omitiendo"))
                            continue
                        self.agregar_plato(codigo, nombre, categoria, precio)
                        self.menu[codigo]['disponible'] = disponible
                        exitosos += 1
                    except Exception as e:
                        errores.append((num, str(e)))
        except FileNotFoundError:
            return {'exitosos':0,'errores':[(0,f"Archivo no encontrado: {archivo}")]}
        except IOError as e:
            return {'exitosos':0,'errores':[(0,f"Error I/O: {e}")]}
        return {'exitosos':exitosos,'errores':errores}
