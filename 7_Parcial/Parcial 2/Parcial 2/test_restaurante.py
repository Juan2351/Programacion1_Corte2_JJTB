#!/usr/bin/env python3
from sistema_restaurante import *

print("\n" + "="*70)
print("SISTEMA DE RESTAURANTE - PRUEBAS DE PRESENTACIÓN")
print("="*70)

try:
    print("\n1. Configurando mesas...")
    restaurante = SistemaRestaurante(num_mesas=5, tasa_impuesto=0.16, propina_sugerida=0.15)
    restaurante.configurar_mesa(1, 4)
    restaurante.configurar_mesa(2, 2)
    restaurante.configurar_mesa(3, 6)
    print("✓ Mesas configuradas")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n2. Agregando platos...")
    restaurante.agregar_plato("E001", "Ensalada César", "entrada", 85.00)
    restaurante.agregar_plato("P001", "Filete de Res", "plato_fuerte", 350.00)
    restaurante.agregar_plato("P002", "Pasta Alfredo", "plato_fuerte", 180.00)
    restaurante.agregar_plato("D001", "Tiramisú", "postre", 95.00)
    restaurante.agregar_plato("B001", "Limonada", "bebida", 45.00)
    print("✓ Platos agregados")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n3. Reservando mesa...")
    restaurante.reservar_mesa(1, 3, "14:30")
    print("✓ Mesa 1 reservada para 3 comensales")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n4. Creando pedido...")
    id_pedido = restaurante.crear_pedido(1)
    print(f"✓ Pedido creado: {id_pedido}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n5. Agregando items...")
    restaurante.agregar_item(id_pedido, "E001", 2)
    restaurante.agregar_item(id_pedido, "P001", 2)
    restaurante.agregar_item(id_pedido, "B001", 3)
    print("✓ Items agregados")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n6. Calculando totales...")
    totales = restaurante.calcular_total(id_pedido, propina_porcentaje=0.18)
    print(f"Subtotal: ${totales['subtotal']:.2f}\nImpuesto: ${totales['impuesto']:.2f}\nPropina: ${totales['propina']:.2f}\nTotal: ${totales['total']:.2f}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n7. Procesando pago...")
    resultado_pago = restaurante.pagar_pedido(id_pedido, propina_porcentaje=0.18)
    print(f"✓ Pago procesado. Total: ${resultado_pago['total']:.2f}")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n8. Liberando mesa...")
    restaurante.liberar_mesa(1)
    print("✓ Mesa 1 liberada")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n9. Generando reportes...")
    print(restaurante.reporte_ventas_dia())
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n10. Exportando menú...")
    restaurante.exportar_menu("menu_test.txt")
    print("✓ Menú exportado correctamente")
except Exception as e:
    print(f"✗ Error: {e}")

try:
    print("\n11. Probando excepciones...")
    try:
        restaurante.agregar_item(id_pedido, "X999", 1)
    except PlatoNoEncontrado as e:
        print(f"✓ Excepción capturada (plato): {e}")
    try:
        restaurante.reservar_mesa(2, 10, "18:00")
    except CapacidadExcedida as e:
        print(f"✓ Excepción capturada (capacidad): {e}")
except Exception as e:
    print(f"✗ Error general: {e}")

print("\n" + "="*70)
print("PRUEBAS COMPLETADAS")
print("="*70)
