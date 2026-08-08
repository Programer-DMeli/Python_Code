
#Implementamos una lista enlazada con los siguientes funciones
class Nodo:
    def __init__(self, numero):
        self.numero = numero
        self.siguiente = None

class linkedList:
    def __init__(self):
        self.cabeza = None 


    def insertar_inicio(self, numero): 
        nuevo_nodo = Nodo(numero)
        if(self.cabeza == None):
            self.cabeza = nuevo_nodo 
            return

        nuevo_nodo.siguiente = self.cabeza 
        self.cabeza = nuevo_nodo    

    def insertar_final(self, numero):
        nuevo_nodo = Nodo(numero)

        if self.cabeza == None:
            self.cabeza = nuevo_nodo
            return
        
        current = self.cabeza 
        while (current.siguiente):
            current = current.siguiente 
        
        current.siguiente = nuevo_nodo 

    def añadir_position(self, posicion, numero):
        
        nuevo_nodo = Nodo(numero)
    
        if self.cabeza is None: 
            self.cabeza = nuevo_nodo
            return
        
        if posicion == 0:
            nuevo_nodo.siguiente = self.cabeza 
            self.cabeza = nuevo_nodo 
            return
        
        actual = self.cabeza
        contador = 0
        while actual is not None and contador < posicion -1:  
            actual = actual.siguiente
            contador += 1

        nuevo_nodo.siguiente = actual.siguiente 

        actual.siguiente = nuevo_nodo 

    def eliminar_elemento(self, valor):
        if self.cabeza is None:
            print("La lista está vacía")
            return
        
        if self.cabeza.numero == valor:
            self.cabeza = self.cabeza.siguiente 
            return
        
        actual = self.cabeza
        while actual.siguiente is not None:
            if actual.siguiente.numero == valor:
            
                actual.siguiente = actual.siguiente.siguiente
                return
            actual = actual.siguiente

    def buscar_elemento(self, numero):
        actual = self.cabeza 
        while actual is not None:  
            if actual.numero == numero:
                return True
            actual = actual.siguiente
        return False  

    def Lenghtlist(self):
        current = self.cabeza
        count = 0
        while current != None:
            count += 1
            current = current.siguiente
        return count
    
    def imprimir(self):
        current = self.cabeza
        while current:
            print(current.numero, end=" -> ")
            current = current.siguiente



###---Insertamos datos---###
list = linkedList()
list.insertar_inicio(10)
list.insertar_inicio(20)
list.insertar_inicio(40)
list.insertar_final(50)

#--Imprimimos datos --- 
print("-"*20)
print(f"El elemento se encuentra en la lista: {list.buscar_elemento(10)}")
print(f"Hay {list.Lenghtlist()}, elementos en la lista")
print(list.imprimir())
print("Insertamos elementos")
list.añadir_position(2, 30)
print("-" * 20)
print(list.imprimir())
list.eliminar_elemento(40)
print("Eliminamos un valor")
print(list.imprimir())