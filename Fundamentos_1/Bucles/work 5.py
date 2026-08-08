#New Exercise:
#Diccionaru
print("Ingresa una lista de alumnos y sus calificaciones:   ")

cantidad = int(input("Ingresa la cantidad de alumnos: "))
alumnos = {}
for i in range(cantidad):
    nombre = input("Ingresa el nombre del alumno: ")
    if nombre in alumnos:
        print("Ya existe en la lista ")
    while True:
        try: 
            calificacion = int(input(f"Ingrese la calificacion de {nombre}: "))
            if 0 <= calificacion <= 20:
                break
            else:
                print("La calificación debe estar entre 0 y 20.")
        except ValueError:
            print("Entrada inválida, por favor ingresa un número válido.")
    alumnos[nombre] = calificacion
print("-" * 40)
print("¿Desea saber solamente las calificaciones de los alumnos? (si/no)")
respuesta = input("Respuesta: ").lower()
if respuesta == "si":
    print("Las calificaciones de los alumnos son:")
    print(list(alumnos.values()))
else:
    print("No se mostrarán las calificaciones de los alumnos.")
print("-" * 40)       
print("¿Quieres saber la calificación de algún alumno en específico? (si/no)")
respuesta = input("Respuesta: ").lower()
if respuesta == "si":
    nombre_buscado = input("Ingresa el nombre del alumno que deseas buscar: ")
    if nombre_buscado in alumnos:
        resultado = alumnos.get(nombre_buscado)
        print(f"La calificación de {nombre_buscado} es: {resultado}")
    else:
        print(f"No se encontró al alumno {nombre_buscado} en la lista.")
    