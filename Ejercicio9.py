contra = "CARMEN"
contador_intentos = 0
rendirse = False
intento = input("Introduce la contraseña: ")


while intento != contra and contador_intentos < 2:
    contador_intentos += 1
    print("Contraseña incorrecta. Inténtalo de nuevo.")
    continuar = input("¿Quieres seguir intentando? (s/n): ")
    if continuar.lower() == 'n':
        rendirse = True
        break
    intento = input("Introduce la contraseña: ")

if intento == contra:
    print("Contraseña correcta. Acceso concedido.")
elif rendirse:
    print("Has decidido Rendirte.")
else:
    print("Has superado el número máximo de intentos. Acceso denegado.")
