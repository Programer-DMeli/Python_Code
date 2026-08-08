#Funcion de generar strings de digitos binarios


# n -> sera el valor limite
def generar_binarios(n, cadena_actual=""):
    # si tamaño de las cadenas son igual a n,  terminamos
    if len(cadena_actual) == n:
        print(cadena_actual)
        return 
    #le agregamos 0 a la actual cadena
    generar_binarios(n, cadena_actual + "0")

    #le agregamos 1 a la actual cadena
    generar_binarios(n, cadena_actual + "1")


print("Caso de Prueba 1: N = 1")
generar_binarios(1)

print("Caso de Prueba 2: N = 2")
generar_binarios(2)

print("Caso de Prueba 3: N = 3")
generar_binarios(3)

print("Caso de Prueba 4: N = 4")
generar_binarios(4)



    