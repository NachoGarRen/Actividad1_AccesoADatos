colores_conocidos = ["verde", "rojo", "azul", "amarillo", "naranja", "rosa", "negro", "blanco", "morado"]
colores = []
no_colores = []
palabras = []

for i in range(8):
    palabra = input(f"Introduce la palabra {i+1}: ").lower()
    palabras.append(palabra)

for palabra in palabras:
    if palabra in colores_conocidos:
        colores.append(palabra)
    else:
        no_colores.append(palabra)

palabras_ordenadas = colores + no_colores

print("\nPalabras ordenadas (colores primero):")
print(palabras_ordenadas)