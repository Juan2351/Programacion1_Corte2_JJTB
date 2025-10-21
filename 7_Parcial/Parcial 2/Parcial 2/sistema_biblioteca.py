#!/usr/bin/env python3
"""
sistema_biblioteca.py
Implementación completa del Sistema de Gestión de Biblioteca Digital.

Incluye:
- Excepciones personalizadas
- Clase SistemaBiblioteca con todas las funciones implementadas
- Docstrings y comentarios explicativos en bloques de lógica compleja
"""
from datetime import datetime, timedelta
from collections import Counter

# -----------------------------------------------------------------------------
# Excepciones personalizadas
# -----------------------------------------------------------------------------
class ErrorBiblioteca(Exception):
    """Excepción base para el sistema de biblioteca."""
    pass

class LibroNoEncontrado(ErrorBiblioteca):
    """Se lanza cuando un libro no existe en el catálogo."""
    def __init__(self, isbn):
        self.isbn = isbn
        super().__init__(f"Libro con ISBN {isbn} no encontrado")

class LibroNoDisponible(ErrorBiblioteca):
    """Se lanza cuando no hay copias disponibles de un libro."""
    def __init__(self, isbn, titulo):
        self.isbn = isbn
        self.titulo = titulo
        super().__init__(f"No hay copias disponibles de '{titulo}'")

class UsuarioNoRegistrado(ErrorBiblioteca):
    """Se lanza cuando el usuario no existe en el sistema."""
    def __init__(self, id_usuario):
        self.id_usuario = id_usuario
        super().__init__(f"Usuario con ID '{id_usuario}' no está registrado")

class LimitePrestamosExcedido(ErrorBiblioteca):
    """Se lanza cuando el usuario intenta exceder su límite de préstamos."""
    def __init__(self, id_usuario, limite):
        self.id_usuario = id_usuario
        self.limite = limite
        super().__init__(f"Usuario {id_usuario} excede límite de {limite} préstamos")

class PrestamoVencido(ErrorBiblioteca):
    """Se lanza al intentar renovar un préstamo ya vencido."""
    def __init__(self, id_prestamo, dias_retraso):
        self.id_prestamo = id_prestamo
        self.dias_retraso = dias_retraso
        super().__init__(f"Préstamo {id_prestamo} está vencido por {dias_retraso} días")

# -----------------------------------------------------------------------------
# Clase principal: SistemaBiblioteca
# -----------------------------------------------------------------------------
class SistemaBiblioteca:
    """
    Sistema completo de gestión de biblioteca digital.

    Estructuras de datos:
    - catalogo: {isbn: {'titulo', 'autor', 'anio', 'categoria', 'copias_totales', 'copias_disponibles'}}
    - usuarios: {id_usuario: {'nombre', 'email', 'fecha_registro', 'prestamos_activos', 'historial'}}
    - prestamos: {id_prestamo: {'isbn', 'id_usuario', 'fecha_prestamo', 'fecha_vencimiento', 'fecha_devolucion', 'multa'}}
    """

    def __init__(self, dias_prestamo=14, multa_por_dia=1.0, limite_prestamos=3):
        """
        Inicializa el sistema.

        Args:
            dias_prestamo (int): Días permitidos para cada préstamo
            multa_por_dia (float): Multa diaria por retraso
            limite_prestamos (int): Máximo de préstamos simultáneos por usuario
        """
        # Estructuras principales
        self.catalogo = {}
        self.usuarios = {}
        self.prestamos = {}

        # Configuración del sistema
        self.dias_prestamo = dias_prestamo
        self.multa_por_dia = multa_por_dia
        self.limite_prestamos = limite_prestamos

        # Contador interno para generar IDs únicos de préstamos
        self._contador_prestamos = 0

    # ----------------- Métodos auxiliares -----------------
    def _generar_id_prestamo(self):
        """Genera un ID único incremental para préstamos (formato P000001)."""
        self._contador_prestamos += 1
        return f"P{self._contador_prestamos:06d}"

    def _validar_libro_existe(self, isbn):
        """Lanza LibroNoEncontrado si el ISBN no está en el catálogo."""
        if isbn not in self.catalogo:
            raise LibroNoEncontrado(isbn)
        return self.catalogo[isbn]

    def _validar_usuario_existe(self, id_usuario):
        """Lanza UsuarioNoRegistrado si el ID no está en el sistema."""
        if id_usuario not in self.usuarios:
            raise UsuarioNoRegistrado(id_usuario)
        return self.usuarios[id_usuario]

    def _calcular_multas_pendientes(self, id_usuario):
        """
        Suma multas acumuladas de préstamos vencidos asignados al usuario.
        - Recorre los préstamos vencidos y suma los que pertenecen al usuario.
        """
        total = 0.0
        for p in self.prestamos_vencidos():
            if p['id_usuario'] == id_usuario:
                total += p['multa_acumulada']
        return total

    # -----------------------------------------------------------------------------
    # Gestión del catálogo
    # -----------------------------------------------------------------------------
    def agregar_libro(self, isbn, titulo, autor, anio, categoria, copias):
        """
        Agrega un libro al catálogo con validaciones.
        Validaciones:
        - ISBN: string de 13 dígitos
        - Título y autor no vacíos
        - Año entre 1000 y año actual
        - Copias >= 1
        Raises:
            ValueError: si falla validación
            KeyError: si ISBN ya existe
        """
        if not (isinstance(isbn, str) and isbn.isdigit() and len(isbn) == 13):
            raise ValueError("ISBN debe ser un string de 13 dígitos numéricos.")

        if not titulo or not autor:
            raise ValueError("Título y Autor no pueden estar vacíos.")

        if not (isinstance(anio, int) and 1000 <= anio <= datetime.now().year):
            raise ValueError(f"Año debe ser un entero entre 1000 y {datetime.now().year}.")

        if not (isinstance(copias, int) and copias >= 1):
            raise ValueError("Las copias deben ser un entero mayor o igual a 1.")

        if isbn in self.catalogo:
            raise KeyError(f"El ISBN {isbn} ya existe en el catálogo.")

        self.catalogo[isbn] = {
            'titulo': titulo,
            'autor': autor,
            'anio': anio,
            'categoria': categoria,
            'copias_totales': copias,
            'copias_disponibles': copias
        }

    def actualizar_copias(self, isbn, cantidad_cambio):
        """
        Actualiza número de copias (puede aumentar o disminuir).
        Verifica que no queden totales o disponibles negativos.
        """
        libro = self._validar_libro_existe(isbn)
        nuevo_total = libro['copias_totales'] + cantidad_cambio
        nuevo_disponible = libro['copias_disponibles'] + cantidad_cambio

        if nuevo_total < 0:
            raise ValueError("La cantidad a reducir excede las copias totales.")

        if nuevo_disponible < 0:
            raise ValueError("La cantidad a reducir excede las copias disponibles (algunas están prestadas).")

        libro['copias_totales'] = nuevo_total
        libro['copias_disponibles'] = nuevo_disponible

    def buscar_libros(self, criterio='titulo', valor='', categoria=None):
        """
        Busca libros por 'titulo', 'autor' o 'anio'.
        Búsqueda parcial case-insensitive; categoría opcional.
        Retorna lista de diccionarios con clave 'isbn' incluida.
        """
        resultados = []
        valor_busqueda = str(valor).lower()

        for isbn, libro in self.catalogo.items():
            # Filtrar por categoría si se provee
            if categoria and libro['categoria'].lower() != categoria.lower():
                continue

            if criterio == 'titulo':
                campo = libro['titulo'].lower()
            elif criterio == 'autor':
                campo = libro['autor'].lower()
            elif criterio == 'anio':
                # coincidencia exacta para año
                try:
                    if int(valor_busqueda) == libro['anio']:
                        libro_c = libro.copy(); libro_c['isbn'] = isbn
                        resultados.append(libro_c)
                except ValueError:
                    pass
                continue
            else:
                raise ValueError("Criterio de búsqueda no válido (usar 'titulo', 'autor' o 'anio').")

            if valor_busqueda in campo:
                libro_c = libro.copy()
                libro_c['isbn'] = isbn
                resultados.append(libro_c)

        return resultados

    # -----------------------------------------------------------------------------
    # Gestión de usuarios
    # -----------------------------------------------------------------------------
    def registrar_usuario(self, id_usuario, nombre, email):
        """
        Registra un nuevo usuario con validaciones básicas de email y nombre.
        """
        if id_usuario in self.usuarios:
            raise ValueError(f"El ID de usuario '{id_usuario}' ya está registrado.")

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        if not (isinstance(email, str) and '@' in email and '.' in email):
            raise ValueError("Formato de email no válido.")

        self.usuarios[id_usuario] = {
            'nombre': nombre,
            'email': email,
            'fecha_registro': datetime.now(),
            'prestamos_activos': [],
            'historial': []
        }

    def obtener_estado_usuario(self, id_usuario):
        """
        Retorna info clave del usuario:
        - nombre, lista de prestamos activos, puede_prestar (según límite y multas), multas_pendientes
        """
        usuario = self._validar_usuario_existe(id_usuario)
        multas_pendientes = self._calcular_multas_pendientes(id_usuario)
        limite_ok = len(usuario['prestamos_activos']) < self.limite_prestamos
        multas_ok = multas_pendientes <= 50.0
        return {
            'nombre': usuario['nombre'],
            'prestamos_activos': usuario['prestamos_activos'],
            'puede_prestar': limite_ok and multas_ok,
            'multas_pendientes': multas_pendientes
        }

    # -----------------------------------------------------------------------------
    # Gestión de préstamos
    # -----------------------------------------------------------------------------
    def prestar_libro(self, isbn, id_usuario):
        """
        Realiza un préstamo, actualiza catálogo y usuario.
        Validaciones: existencia, disponibilidad, límite, multas pendientes.
        Retorna id_prestamo único.
        """
        libro = self._validar_libro_existe(isbn)
        usuario = self._validar_usuario_existe(id_usuario)

        if libro['copias_disponibles'] <= 0:
            raise LibroNoDisponible(isbn, libro['titulo'])

        if len(usuario['prestamos_activos']) >= self.limite_prestamos:
            raise LimitePrestamosExcedido(id_usuario, self.limite_prestamos)

        multas = self._calcular_multas_pendientes(id_usuario)
        if multas > 50.0:
            raise ValueError(f"No se puede prestar. Usuario {id_usuario} tiene ${multas} en multas pendientes (Límite: $50.0).")

        id_prestamo = self._generar_id_prestamo()
        hoy = datetime.now()
        fecha_vencimiento = hoy + timedelta(days=self.dias_prestamo)

        self.prestamos[id_prestamo] = {
            'isbn': isbn,
            'id_usuario': id_usuario,
            'fecha_prestamo': hoy,
            'fecha_vencimiento': fecha_vencimiento,
            'fecha_devolucion': None,
            'multa': 0.0
        }

        libro['copias_disponibles'] -= 1
        usuario['prestamos_activos'].append(id_prestamo)

        return id_prestamo

    def devolver_libro(self, id_prestamo):
        """
        Procesa devolución: calcula días de retraso y multa, actualiza libro y usuario.
        Retorna dict con 'dias_retraso', 'multa' y 'mensaje'.
        """
        if id_prestamo not in self.prestamos:
            raise KeyError(f"Préstamo con ID {id_prestamo} no existe.")

        prestamo = self.prestamos[id_prestamo]
        if prestamo['fecha_devolucion'] is not None:
            raise ValueError(f"El préstamo {id_prestamo} ya fue devuelto el {prestamo['fecha_devolucion']}.")

        fecha_devolucion = datetime.now()
        dias_retraso = (fecha_devolucion - prestamo['fecha_vencimiento']).days
        multa = 0.0
        mensaje = "Devolución exitosa. Gracias."

        if dias_retraso > 0:
            multa = dias_retraso * self.multa_por_dia
            mensaje = f"Devolución con {dias_retraso} días de retraso. Multa: ${multa:.2f}"

        prestamo['fecha_devolucion'] = fecha_devolucion
        prestamo['multa'] = multa

        # actualizar libro (si existe)
        try:
            libro = self._validar_libro_existe(prestamo['isbn'])
            libro['copias_disponibles'] += 1
        except LibroNoEncontrado:
            # Si el libro fue eliminado del catálogo, simplemente avisamos (no interrumpimos)
            print(f"Advertencia: Libro {prestamo['isbn']} no encontrado al devolver.")

        # actualizar usuario (mover de activos a historial)
        try:
            usuario = self._validar_usuario_existe(prestamo['id_usuario'])
            if id_prestamo in usuario['prestamos_activos']:
                usuario['prestamos_activos'].remove(id_prestamo)
            usuario['historial'].append(id_prestamo)
        except UsuarioNoRegistrado:
            print(f"Advertencia: Usuario {prestamo['id_usuario']} no encontrado al devolver.")

        return {
            'dias_retraso': max(0, dias_retraso),
            'multa': multa,
            'mensaje': mensaje
        }

    def renovar_prestamo(self, id_prestamo):
        """
        Renueva préstamo por otros N días a partir de hoy si no está vencido.
        Lanza PrestamoVencido si ya pasó la fecha de vencimiento.
        """
        if id_prestamo not in self.prestamos:
            raise KeyError(f"Préstamo con ID {id_prestamo} no existe.")

        prestamo = self.prestamos[id_prestamo]

        if prestamo['fecha_devolucion'] is not None:
            raise ValueError("No se puede renovar un préstamo ya devuelto.")

        hoy = datetime.now()
        if hoy > prestamo['fecha_vencimiento']:
            dias_retraso = (hoy - prestamo['fecha_vencimiento']).days
            raise PrestamoVencido(id_prestamo, dias_retraso)

        prestamo['fecha_vencimiento'] = hoy + timedelta(days=self.dias_prestamo)

    # -----------------------------------------------------------------------------
    # Estadísticas y reportes
    # -----------------------------------------------------------------------------
    def libros_mas_prestados(self, n=10):
        """
        Retorna una lista de los N libros más prestados.
        Basado en el historial de la estructura self.prestamos.
        """
        contador = Counter(p['isbn'] for p in self.prestamos.values())
        resultados = []
        for isbn, cantidad in contador.most_common(n):
            try:
                titulo = self.catalogo[isbn]['titulo']
            except KeyError:
                titulo = "LIBRO ELIMINADO"
            resultados.append((isbn, titulo, cantidad))
        return resultados

    def usuarios_mas_activos(self, n=5):
        """
        Calcula usuarios más activos por número total de préstamos (activos+historial).
        """
        lista = []
        for id_u, u in self.usuarios.items():
            total = len(u['prestamos_activos']) + len(u['historial'])
            lista.append((id_u, u['nombre'], total))
        lista.sort(key=lambda x: x[2], reverse=True)
        return lista[:n]

    def estadisticas_categoria(self, categoria):
        """
        Genera estadísticas agregadas para una categoría dada.
        Devuelve total de libros, copias totales, copias prestadas, tasa y libro más popular.
        """
        libros_cat = [ (isbn, l) for isbn,l in self.catalogo.items() if l['categoria'].lower()==categoria.lower() ]
        if not libros_cat:
            return {
                'total_libros': 0,
                'total_copias': 0,
                'copias_prestadas': 0,
                'tasa_prestamo': 0.0,
                'libro_mas_popular': None
            }
        total_libros = len(libros_cat)
        total_copias = sum(l['copias_totales'] for _,l in libros_cat)
        copias_disponibles = sum(l['copias_disponibles'] for _,l in libros_cat)
        copias_prestadas = total_copias - copias_disponibles
        tasa = (copias_prestadas / total_copias) * 100 if total_copias>0 else 0.0

        # libro mas popular dentro de la categoria
        contador = Counter(p['isbn'] for p in self.prestamos.values() if p['isbn'] in dict(libros_cat))
        libro_mas = None
        if contador:
            isbn_pop = contador.most_common(1)[0][0]
            libro_mas = self.catalogo.get(isbn_pop, {}).get('titulo', None)

        return {
            'total_libros': total_libros,
            'total_copias': total_copias,
            'copias_prestadas': copias_prestadas,
            'tasa_prestamo': round(tasa,2),
            'libro_mas_popular': libro_mas
        }

    def prestamos_vencidos(self):
        """
        Retorna una lista con info de préstamos vencidos y no devueltos:
        id_prestamo, isbn, titulo, id_usuario, dias_retraso, multa_acumulada
        """
        hoy = datetime.now()
        vencidos = []
        for id_p, p in self.prestamos.items():
            if p['fecha_devolucion'] is None and hoy > p['fecha_vencimiento']:
                dias = (hoy - p['fecha_vencimiento']).days
                multa = round(dias * self.multa_por_dia, 2)
                titulo = self.catalogo.get(p['isbn'], {}).get('titulo', 'LIBRO ELIMINADO')
                vencidos.append({
                    'id_prestamo': id_p,
                    'isbn': p['isbn'],
                    'titulo': titulo,
                    'id_usuario': p['id_usuario'],
                    'dias_retraso': dias,
                    'multa_acumulada': multa
                })
        return vencidos

    def reporte_financiero(self, fecha_inicio=None, fecha_fin=None):
        """
        Genera reporte financiero sobre multas.
        - Si se pasan fechas, filtra devoluciones por fecha_devolucion.
        """
        multas_pagadas = 0.0
        prestamos_con_multa_pagada = 0

        for p in self.prestamos.values():
            if p['fecha_devolucion'] is not None and p['multa']>0:
                if fecha_inicio and p['fecha_devolucion'] < fecha_inicio:
                    continue
                if fecha_fin and p['fecha_devolucion'] > fecha_fin:
                    continue
                multas_pagadas += p['multa']
                prestamos_con_multa_pagada += 1

        multas_pendientes = sum(v['multa_acumulada'] for v in self.prestamos_vencidos())
        total_multas = round(multas_pagadas + multas_pendientes,2)
        total_prestamos_con_multa = prestamos_con_multa_pagada + len(self.prestamos_vencidos())
        promedio = round((multas_pagadas / prestamos_con_multa_pagada),2) if prestamos_con_multa_pagada>0 else 0.0

        return {
            'total_multas': total_multas,
            'multas_pagadas': round(multas_pagadas,2),
            'multas_pendientes': round(multas_pendientes,2),
            'prestamos_con_multa': total_prestamos_con_multa,
            'promedio_multa_pagada': promedio
        }

    # -----------------------------------------------------------------------------
    # Importar / Exportar
    # -----------------------------------------------------------------------------
    def exportar_catalogo(self, archivo='catalogo.txt'):
        """
        Exporta catálogo a un archivo de texto en formato:
        ISBN|Título|Autor|Año|Categoría|CopiasTotales
        Maneja excepciones de I/O y re-lanza errores para el llamador.
        """
        try:
            with open(archivo, 'w', encoding='utf-8') as f:
                for isbn, l in self.catalogo.items():
                    f.write(f"{isbn}|{l['titulo']}|{l['autor']}|{l['anio']}|{l['categoria']}|{l['copias_totales']}\n")
        except IOError as e:
            print(f"Error al exportar catálogo: {e}")
            raise

    def importar_catalogo(self, archivo='catalogo.txt'):
        """
        Importa un catálogo desde archivo y utiliza agregar_libro para validar
        cada línea. No sobrescribe duplicados.
        Retorna dict con contadores de exitosos y lista de errores (linea, error).
        """
        exitosos = 0
        errores = []
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                for num, linea in enumerate(f, start=1):
                    linea = linea.strip()
                    if not linea:
                        continue
                    partes = linea.split('|')
                    if len(partes) != 6:
                        errores.append((num, "Formato incorrecto (6 campos requeridos)"))
                        continue
                    try:
                        isbn = partes[0].strip()
                        titulo = partes[1].strip()
                        autor = partes[2].strip()
                        anio = int(partes[3].strip())
                        categoria = partes[4].strip()
                        copias = int(partes[5].strip())
                        if isbn in self.catalogo:
                            errores.append((num, f"ISBN {isbn} ya existe, omitiendo"))
                            continue
                        self.agregar_libro(isbn, titulo, autor, anio, categoria, copias)
                        exitosos += 1
                    except Exception as e:
                        errores.append((num, str(e)))
        except FileNotFoundError:
            return {'exitosos': 0, 'errores': [(0, f"Archivo no encontrado: {archivo}")]}
        except IOError as e:
            return {'exitosos': 0, 'errores': [(0, f"Error I/O: {e}")]}
        return {'exitosos': exitosos, 'errores': errores}


if __name__ == "__main__":
    b = SistemaBiblioteca()
    print("SistemaBiblioteca inicializado. Agrega libros y ejecuta pruebas.")
