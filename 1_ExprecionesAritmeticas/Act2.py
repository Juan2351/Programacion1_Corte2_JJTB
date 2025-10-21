"""
EXPRESIONES ARITMÉTICAS CLARAS - Actividad 2
Este código demuestra la comprensión correcta de expresiones aritméticas en Python.
Muestra precedencia de operadores, asociatividad y uso correcto de paréntesis.
"""

print("=" * 70)
print("EXPRESIONES ARITMÉTICAS EN PYTHON - Entendiendo las Reglas")
print("=" * 70)
print()

# Regla 1: Precedencia de Operadores (PEMDAS)
print("REGLA 1: PRECEDENCIA DE OPERADORES")
print("-" * 70)
print("Orden: Paréntesis > Exponentes > Multiplicar/Dividir/Módulo > Sumar/Restar")
print()

expression = "5 + 3 * 2"
result = 5 + 3 * 2
print(f"{expression}")
print(f"Paso 1: 3 * 2 = 6  (multiplicación primero)")
print(f"Paso 2: 5 + 6 = 11")
print(f"Resultado: {result}")
print()

expression2 = "(5 + 3) * 2"
result2 = (5 + 3) * 2
print(f"Paso 1: (5 + 3) = 8  (paréntesis primero)")
print(f"Paso 2: 8 * 2 = {8 * 2}")
print(f"Resultado: {result2}")
print()

# Regla 2: Tipos de División
print("REGLA 2: TIPOS DE DIVISIÓN")
print("-" * 70)

a, b = 7, 2
print(f"Dado: a = {a}, b = {b}")
print()

regular_div = a / b
print(f"División Normal (/)")
print(f"  {a} / {b} = {regular_div:.2f}")
print(f"  Tipo: {type(regular_div).__name__}")
print(f"  Siempre retorna float")
print()

floor_div = a // b
print(f"División Entera (//)")
print(f"  {a} // {b} = {floor_div}")
print(f"  Tipo: {type(floor_div).__name__}")
print(f"  Retorna solo la parte entera")
print()

modulo = a % b
print(f"Módulo (%)")
print(f"  {a} % {b} = {modulo}")
print(f"  Retorna el resto de la división")
print(f"  Útil para: verificar par/impar, ciclos, etc.")
print()

# Regla 3: Operador de Potencia
print("REGLA 3: OPERADOR DE POTENCIA")
print("-" * 70)

base, exp = 2, 3
power_result = base ** exp
print(f"Operador de potencia: **")
print(f"  {base} ** {exp} = {power_result}")
print(f"  Significa: {base} × {base} × {base} = {power_result}")
print()

print(f"⚠️  WARNING: ^ is NOT power!")
xor_result = base ^ exp
print(f"  {base} ^ {exp} = {xor_result}  (This is XOR, not power)")
print()

# Rule 4: Associativity
print("RULE 4: ASSOCIATIVITY (Left to Right)")
print("-" * 70)

expr = "20 / 4 / 2"
result = 20 / 4 / 2
print(f"{expr}")
print(f"Step 1: 20 / 4 = 5.0  (left to right)")
print(f"Step 2: 5.0 / 2 = 2.5")
print(f"Result: {result}")
print()

expr2 = "20 / (4 / 2)"
result2 = 20 / (4 / 2)
print(f"{expr2}")
print(f"Step 1: (4 / 2) = 2.0  (parentheses first)")
print(f"Step 2: 20 / 2.0 = 10.0")
print(f"Result: {result2}")
print()

# Rule 5: Type Conversion
print("RULE 5: AUTOMATIC TYPE CONVERSION")
print("-" * 70)

int_val = 5
float_val = 3.0

result_mixed = int_val + float_val
print(f"int + float:")
print(f"  {int_val} + {float_val} = {result_mixed}")
print(f"  Type: {type(result_mixed).__name__}")
print(f"  Rule: int + float = float")
print()

result_div = 10 / 2
print(f"Division always returns float:")
print(f"  10 / 2 = {result_div}")
print(f"  Type: {type(result_div).__name__}")
print()

result_floor = 10 // 2
print(f"Floor division returns int:")
print(f"  10 // 2 = {result_floor}")
print(f"  Type: {type(result_floor).__name__}")
print()

# Rule 6: Negative Numbers
print("RULE 6: NEGATIVE NUMBERS")
print("-" * 70)

print(f"Subtracting a negative = Adding:")
print(f"  5 - (-3) = 5 + 3 = {5 - (-3)}")
print()

print(f"Negative × Negative = Positive:")
print(f"  -5 × -3 = {-5 * -3}")
print()

print(f"Negative × Positive = Negative:")
print(f"  -5 × 3 = {-5 * 3}")
print()

# Rule 7: Complex Expressions
print("RULE 7: COMPLEX EXPRESSIONS")
print("-" * 70)

complex_expr = "2 + 3 * 4 - 5 / 2"
result = 2 + 3 * 4 - 5 / 2
print(f"{complex_expr}")
print(f"Step 1: 3 * 4 = 12  (multiplication)")
print(f"Step 2: 5 / 2 = 2.5  (division)")
print(f"Step 3: 2 + 12 = 14  (addition, left to right)")
print(f"Step 4: 14 - 2.5 = 11.5  (subtraction)")
print(f"Result: {result}")
print()

# Real World Examples
print("=" * 70)
print("REAL WORLD EXAMPLES")
print("=" * 70)
print()

# Example 1: Tax Calculation
print("Example 1: Calculate 15% tax on $150")
print("-" * 70)

subtotal = 100
additional = 50
tax_rate = 0.15

wrong_way = subtotal + additional * tax_rate
print(f"❌ Wrong: {subtotal} + {additional} * {tax_rate} = ${wrong_way}")
print(f"   (Calculates tax only on ${additional})")
print()

correct_way = (subtotal + additional) * tax_rate
print(f"✅ Correct: ({subtotal} + {additional}) * {tax_rate} = ${correct_way}")
print(f"   (Calculates tax on total ${subtotal + additional})")
print()

# Example 2: Temperature Conversion
print("Example 2: Convert 25°C to Fahrenheit")
print("-" * 70)

celsius = 25
fahrenheit = (celsius * 9 / 5) + 32
print(f"Formula: F = (C × 9 / 5) + 32")
print(f"Step 1: {celsius} × 9 = {celsius * 9}")
print(f"Step 2: {celsius * 9} / 5 = {celsius * 9 / 5}")
print(f"Step 3: {celsius * 9 / 5} + 32 = {fahrenheit}")
print(f"Result: {celsius}°C = {fahrenheit}°F")
print()

# Example 3: Average Calculation
print("Example 3: Calculate average of 10, 20, 30")
print("-" * 70)

a, b, c = 10, 20, 30

wrong_avg = a + b + c / 3
print(f"❌ Wrong: {a} + {b} + {c} / 3 = {wrong_avg}")
print(f"   (Only divides {c} by 3)")
print()

correct_avg = (a + b + c) / 3
print(f"✅ Correct: ({a} + {b} + {c}) / 3 = {correct_avg}")
print(f"   (Divides sum by 3)")
print()

# Example 4: Discount Calculation
print("Example 4: Apply 20% discount to $80")
print("-" * 70)

price = 80
discount_percent = 20

discount_amount = price * discount_percent / 100
final_price = price - discount_amount

print(f"Original price: ${price}")
print(f"Discount: {discount_percent}%")
print(f"Discount amount: ${price} × {discount_percent} / 100 = ${discount_amount}")
print(f"Final price: ${price} - ${discount_amount} = ${final_price}")
print()

# Alternative (more efficient)
final_price_alt = price * (1 - discount_percent / 100)
print(f"Alternative: ${price} × (1 - {discount_percent}/100) = ${final_price_alt}")
print()

# Best Practices
print("=" * 70)
print("BEST PRACTICES")
print("=" * 70)
print()

print("1. Use parentheses for clarity:")
print("   ✅ (a + b) * c")
print("   ❌ a + b * c  (works but less clear)")
print()

print("2. Break complex expressions into steps:")
print("   ✅ subtotal = a + b")
print("      total = subtotal * tax")
print("   ❌ total = a + b * tax  (confusing)")
print()

print("3. Use meaningful variable names:")
print("   ✅ total_with_tax = subtotal * (1 + tax_rate)")
print("   ❌ t = s * (1 + r)")
print()

print("4. Add comments for complex formulas:")
print("   ✅ # Convert Celsius to Fahrenheit: F = (C × 9/5) + 32")
print("      fahrenheit = (celsius * 9 / 5) + 32")
print()

print("5. Use floor division when you need integers:")
print("   ✅ pages = total_items // items_per_page")
print("   ❌ pages = int(total_items / items_per_page)")
print()

print("=" * 70)
print("Now you understand how Python evaluates arithmetic expressions!")
print("=" * 70)