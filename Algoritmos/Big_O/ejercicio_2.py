# Ejercicio: Contar números pares e impares en una lista
# Determinar la notación Big O

# Lista proporcionada
valores_n = [12, 45, 7, 89, 34, 56, 23, 90, 11, 67, 43, 78, 5, 61, 29, 84, 37, 52, 18, 73, 41, 66, 9, 88, 31, 57, 24, 79, 14, 62]
def contar_pares_impares(lista):
    cantidad_pares = 0
    cantidad_impares = 0
    
    for numero in lista:
        if numero % 2 == 0:
            cantidad_pares += 1
        else:
            cantidad_impares += 1
    
    return cantidad_pares, cantidad_impares
# Llamar a la función y mostrar resultados
pares, impares = contar_pares_impares(valores_n)

print(f"\nCantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")



