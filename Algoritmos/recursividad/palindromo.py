def es_palindromo(palabra):
    # Limpiamos la palabra (quitar espacios y pasar a minúsculas)
    palabra = palabra.lower().replace(" ", "")
    # CASO BASE: Si queda una letra o ninguna
    if len(palabra) <= 1:
        return True
    # COMPARACIÓN: Si los extremos son iguales
    if palabra[0] == palabra[-1]:
        # Llamada recursiva con el "interior" de la palabra
        return es_palindromo(palabra[1:-1])
    else:
        return False
# Prueba
texto = input("Ingresa el valor: ") 
print(es_palindromo(texto)) 


