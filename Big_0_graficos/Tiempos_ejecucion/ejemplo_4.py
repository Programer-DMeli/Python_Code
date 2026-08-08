#Trabajo con condicionales:
#1.Trabajo con condicionales: Ingrese el stock de un producto y determine lo siguiente:


def condicionales():
    stock = int(input("Ingrese el stock del producto: "))
    if stock == 0:
        print("Sin stock")
    elif 1 <= stock <= 10:
        print("Stock en nivel critico: ")
    elif stock >= 11 and stock <= 29:
        print("Stock bajo")
    elif stock >= 30 and stock <= 59:
        print("Stock de cuidado")
    elif stock >= 60 and stock <= 79:
        print("Stock full")
    else:
        print("Dato ingresado de manera incorrecta")


def calendario():
    print("Calendario")
    #Pedimos al usuario el año y el mes de manera numerica
    
def sumatoria():
    print("Sumatoria")

def masa_muscular():
    print("Masa muscular")

def conteo_numeros():
    print("Conteo de numeros")

def menu():
    print("1.- Condicionales")
    print("2.- Calendario")
    print("3.- Sumatoria")
    print("4.- Masa moscular")
    print("5.- Conteo de numeros")
    print("6.- Salir")


while True:
    menu()
    try:
        opcion = int(input("Ingrese una opcion: "))
        match opcion:
            case 1:
                print("Condicionales")
            case 2:
                print("Calendario")
            case 3:
                print("Sumatoria")
            case 4:
                print("Masa moscular")
            case 5:
                print("Conteo de numeros")
            case 6:
                print("Salir")
                break
            
    except ValueError:
        print("Error de opcion")    

        


    
