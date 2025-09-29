base = float(input("Introduce la base imponible: "))
tipo_iva = input("Introduce el tipo de IVA (general, reducido, superreducido): ").lower()
codigo_promo = input("Introduce el código promocional (sinpromo, mitad, descfijo, porcentaje): ").lower()

if tipo_iva == "general":
    iva = 0.21
elif tipo_iva == "reducido":
    iva = 0.10
elif tipo_iva == "superreducido":
    iva = 0.04
else:
    print("Error, opción no valida.")

precio_iva = base * (1 + iva)

if codigo_promo == "sinpromo":
    descuento = 0
    precio_final = precio_iva
elif codigo_promo == "mitad":
    descuento = precio_iva / 2
    precio_final = precio_iva / 2
elif codigo_promo == "descfijo":
    descuento = 5
    precio_final = precio_iva - 5
elif codigo_promo == "porcentaje":
    descuento = precio_iva * 0.05
    precio_final = precio_iva * 0.95
else:
    print("Error, opción no valida.")

print("\n--- Desglose del cálculo ---")
print(f"Base imponible:        {base:.2f} €")
print(f"IVA (10%):             {base*iva:.2f} €")
print(f"Precio con IVA:        {precio_iva:.2f} €")
print(f"Código promocional:   -{descuento:.2f} €")
print(f"Total a pagar:         {precio_final:.2f} €")