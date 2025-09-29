def ejercicio7(base, tipo_iva, codigo_promo):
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


def ejercicio9(intento):
    contra = "CARMEN"
    contador_intentos = 0
    rendirse = False

    while intento != contra and contador_intentos < 2:
        contador_intentos += 1
        print("Contraseña incorrecta. Inténtalo de nuevo.")
        continuar = input("¿Quieres seguir intentando? (s/n): ")
        if continuar.lower() == 'n':
            rendirse = True
            break
        intento = input("Introduce la contraseña: ")

    if intento == contra:
        return f"Contraseña correcta. Acceso concedido tras {contador_intentos + 1} intento(s)."
    elif rendirse:
        return f"Has decidido rendirte tras {contador_intentos} intento(s)."
    else:
        return f"Has superado el número máximo de intentos ({contador_intentos + 1}). Acceso denegado."


while True:
    print("\n\n=== MENÚ ===")
    print("1. Ejercicio 7: Calcular precio final con IVA y promoción")
    print("2. Ejercicio 9: Intentar adivinar contraseña")
    print("3. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        base = float(input("Introduce la base imponible: "))
        tipo_iva = input("Introduce el tipo de IVA (general, reducido, superreducido): ").lower()
        codigo_promo = input("Introduce el código promocional (sinpromo, mitad, descfijo, porcentaje): ").lower()
        ejercicio7(base, tipo_iva, codigo_promo)
    elif opcion == "2":
        intento = input("Introduce la contraseña: ")
        resultado = ejercicio9(intento)
        print(resultado)
    elif opcion == "3":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Intenta de nuevo.\n")