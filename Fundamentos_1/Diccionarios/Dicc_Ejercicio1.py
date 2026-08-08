#--Agenda Telefonica
#--Agregar contacto
#-Buscar contacto por clave, nombre, telefono
#-Mostrar todos los contactos
#-- Salir

agenda = {}

def agregar():
    try:
        nombre = input("Ingrese el nombre del contacto: ").strip().lower()
        telefono = input("Telefono: ")
        email = input("Ingresa su email: ")
        address = input("Enter your address: ") 
    except ValueError:
        print("The entered format is invalid")
        return
    if nombre in agenda:
        print("The name exist")
    
    else:
        agenda[nombre] = {"telefono": telefono, "email": email, "address": address }
        print(f"Contacto {nombre} agregado exitosamente")


def actualizar_numero():
    nombre = input("Ingrese el nombre a actualizar: ").strip().lower()
    if nombre in agenda:
        nuevo_number = input("Ingresa un nuevo numero: ")
        telefono, email, address = agenda[nombre]
        agenda[nombre] = (nuevo_number, email, address)
        print(f"Telefono de {nombre} actualizado exitosamente")
    else:
        print("Contacto no encontrado")

def buscar_por_nombre():
    nombre = input("Ingresa el nombre a Buscar: ")
    if nombre in agenda:
        datos = agenda[nombre]
        print(f"Contacto encontrado")
        print(f"El nombre es {nombre} y su Telefono es  {datos['telefono']}")
        print(f"Email: {datos['email']}")
        print(f"Direccion: {datos['address']}")
    else:
        print("Nombre no encontrado")

def buscar_por_numero():

    numero = input("Ingresa el Numero a buscar: ")
    for nombre, datos in agenda.items():
        if datos["telefono"] == numero:
            print(f"El nombre es {nombre} y su telefono es {datos['telefono']}")
            print(f"Email: {datos['email']}")
            print(f"Direccion: {datos['address']}")
            break
    else:
        print("Numero no encontrado")
        

def eliminar_contacto():
    nombre = input("Ingresa el nombre a eliminar: ")
    if nombre in agenda:
        del agenda[nombre]
        print(f"Contacto {nombre} eliminado")
    else:
        print("Nombre no encontrado")
        print(f"Contacto {nombre} eliminado")
   
def busqueda_filtro():
    filtro = input("Ingresa los valores: ")
    iniciales_validas = {k: v for k, v in agenda.items() if k.startswith((filtro))}
    if iniciales_validas:
        print(iniciales_validas)
    else:
        print("No se encontraron contactos con esas iniciales")

def mostrar():
    if not agenda:
        print("La agenda está vacía")
    else:
        for nombre, datos in agenda.items():
           print(f"Nombre: {nombre}, Telefono: {datos['telefono']}, Email: {datos['email']}, Direccion: {datos['address']}")
           print("-" * 40)

while True:
    print("----Agenda Telefonica----")
    print("1.- Agregar Contacto")
    print("2.- Actualizar Contacto")
    print("3.- Buscar Nombre ")
    print("4.- Buscar Numero")
    print("5.- Eliminar por Numero")
    print("6.- Busqueda filtrada por iniciales")
    print("7.- Mostrar Contacto")
    print("8.- Salir")

    try:
        integer = int(input("Ingrese la Opcion correcta: "))
    except ValueError:
        print("Opción inválida. Por favor, ingresa un número.")
        continue

    match integer:
        case 1:
            agregar()
        case 2:
            actualizar_numero()
        case 3:
            buscar_por_nombre()
        case 4:
            buscar_por_numero()
        case 5:
             eliminar_contacto()
        case 6: 
              busqueda_filtro()
        case 7:
           mostrar()
        case 8:
            print("Saliendo del programa")
            break
        case _:
            print("Opción inválida. Por favor, ingresa un número válido.")

