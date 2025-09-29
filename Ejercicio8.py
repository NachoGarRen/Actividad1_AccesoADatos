numeros = []
suma_impares = 0
contador_impares = 0
mayor_par = None

while True:
    num = int(input("Introduce un número (negativo para terminar): "))
    
    if num < 0:
        break
    
    numeros.append(num)
    
    if num % 2 != 0:
        suma_impares += num
        contador_impares += 1
    else:
        if mayor_par is None or num > mayor_par:
            mayor_par = num

print("\n--- Resultados ---")
print(f"Números introducidos: {len(numeros)}")

if contador_impares > 0:
    media_impares = suma_impares / contador_impares
    print(f"Media de los números impares: {media_impares:.2f}")
else:
    print("No se introdujeron números impares.")

if mayor_par is not None:
    print(f"Mayor de los números pares: {mayor_par}")
else:
    print("No se introdujeron números pares.")