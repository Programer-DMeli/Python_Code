##--Ahora tu solo. crea una clase Nodo y una clase LinkedList con las siguientes funciones:
#insertar al inicio, insertar al final, insertar en una posicion, eliminar un elemento, imprimir la lista enlazada.

class Nodo:
    def __init__(self, dato):
        self.dato = dato   #creamos un atributp que  va a contener el dato
        self.siguiente = None   #Creamos un atributo que apunta a None

    
class LinkedList:
    def __init__(self):
        self.cabeza = None #Creamos un atributo que es el primer nodo cabeza y este es None 

    def insertar_inicio(self, dato): #Funcion para insertar un nodo al inicio de la lista
        nuevo_nodo = Nodo(dato) #Creamos una instancia de nodo, es decir un objeto que recibe un argumento
        if(self.cabeza == None):
            self.cabeza = nuevo_nodo #Si la lista esta vacia, el nuevo nodo sera el primero
            return
        nuevo_nodo.siguiente = self.cabeza #El nuevo nodo apunta a la cabeza actual 
        self.cabeza = nuevo_nodo #El nuevo nodo se convierte en el  nuevo valor de self.cabeza de la lista
    
    def insertar_final(self, dato): #Funcion para insertar un nodo al final de la lista
        nuevo_nodo = Nodo(dato)
        if self.cabeza == None: #Si la lista esta vacia, el nuevo nodo sera el primero
            self.cabeza = nuevo_nodo #ahora el nuevo nodo es la cabeza de la lista
            return
        current = self.cabeza #creamos una variable que va a recorrer la cantidad de nodos, empezando por la cabeza
        while (current.siguiente): #Mientras el nodo actual tenga un nodo siguiente, seguimos recorriendo
            current = current.siguiente #Actualizamos el nodo actual al siguiente nodo
        current.siguiente = nuevo_nodo #Cuando llegamos al final, el nodo actual apunta al nuevo nodo

    def imprimir(self):
        current = self.cabeza 
        while(current):
            print(current.dato, end=" -> ") #imprimimos el dato del nodo actual
            current = current.siguiente #Actualizamos el nodo actual al siguiente nodo



lista = LinkedList()
lista.insertar_inicio(10)
lista.insertar_inicio(20)
lista.insertar_final(30)
lista.insertar_final(40)
print(lista.imprimir())
    





