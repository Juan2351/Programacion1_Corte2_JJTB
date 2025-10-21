#!/usr/bin/env python3
from sistema_biblioteca import *

print("\n" + "="*70)
print("SISTEMA DE BIBLIOTECA DIGITAL - PRUEBAS DE PRESENTACIÓN")
print("="*70)

try:
    print("\n1. Agregando libros...")
    biblioteca = SistemaBiblioteca(dias_prestamo=7, multa_por_dia=2.0, limite_prestamos=3)
    biblioteca.agregar_libro("9780134685991", "Effective Python", "Brett Slatkin", 2019, "Programación", 5)
    biblioteca.agregar_libro("9780135404676", "Python Crash Course", "Eric Matthes", 2019, "Programación", 3)
    biblioteca.agregar_libro("9781449355739", "Fluent Python", "Luciano Ramalho", 2015, "Programación", 2)
    print("✓ 3 libros agregados")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n2. Registrando usuarios...")
    biblioteca.registrar_usuario("U001", "Ana García", "ana@email.com")
    biblioteca.registrar_usuario("U002", "Carlos López", "carlos@email.com")
    print("✓ 2 usuarios registrados")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n3. Realizando préstamos...")
    id_p1 = biblioteca.prestar_libro("9780134685991", "U001")
    id_p2 = biblioteca.prestar_libro("9780135404676", "U001")
    print(f"✓ Préstamos realizados: {id_p1}, {id_p2}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n4. Buscando libros...")
    resultados = biblioteca.buscar_libros(criterio='autor', valor='Python')
    print(f"✓ Libros encontrados: {len(resultados)}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n5. Devolviendo libro...")
    resultado_dev = biblioteca.devolver_libro(id_p1)
    print(f"✓ Devolución procesada. Retraso: {resultado_dev['dias_retraso']} días. Multa: ${resultado_dev['multa']:.2f}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n6. Libros más prestados...")
    print(biblioteca.libros_mas_prestados(3))
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n7. Estadísticas de categoría...")
    print(biblioteca.estadisticas_categoria("Programación"))
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n8. Reporte financiero...")
    print(biblioteca.reporte_financiero())
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n9. Exportando catálogo...")
    biblioteca.exportar_catalogo("catalogo_backup.txt")
    print("✓ Catálogo exportado correctamente")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "="*70)
print("PRUEBAS COMPLETADAS")
print("="*70)
