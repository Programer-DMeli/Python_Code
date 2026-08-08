class Single_Linked_List:
    class _Nodo:                                                #private class
        def __init__(self,valor):                               #constructor
            self.valor = valor #Self es la que defini el atributo
            self.nodo_siguiente = None #Definimos que el siguiente es un none
            
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamaño = 0

    def __str__(self):                                          #funcion de impresion en consola
        array = []
        nodo_actual = self.cabeza                               #iniciamos con la cabeza de la SLL
        while nodo_actual != None:
            array.append(nodo_actual.valor)
            nodo_actual = nodo_actual.nodo_siguiente
        return str(array) + "Tamaño -> " + str(self.tamaño)     #con esto imprimimos el array con la lista
    
    def append(self,valor):
        nuevo_nodo = self._Nodo(valor)
        if self.cabeza == None and self.cola == None:
            self.cabeza = nuevo_nodo
            self.cola = nuevo_nodo
        else:
            self.cola.nodo_siguiente = nuevo_nodo
            self.cola = nuevo_nodo
        self.tamaño += 1


    def imprimir(self):
        current = self.cabeza
        while current:
            print(current.valor, end=" -> ")
            current = current.nodo_siguiente




sll = Single_Linked_List()
sll.append('A')
sll.append('Walter')
sll.append('Alan Garcia')
sll.append('B')
sll.append('CC')
sll.append('XXXXXXX')
print(sll.__str__())