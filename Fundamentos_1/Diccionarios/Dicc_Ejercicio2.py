#---Ejercicio 2--> Contador de Palabras

#--Requsitos
#----ignorar Mayusculas
# --- Convertir todo a Mayuscula
#--- Usar diccionarios para almacenar cantidades



contador_palabras = {}

oracion = input("Ingresa una oracion: ")
palabras = oracion.lower().split()
for palabra in palabras:
    if palabra in contador_palabras:
        contador_palabras[palabra] += 1
    else:
        contador_palabras[palabra] = 1

print(contador_palabras)
