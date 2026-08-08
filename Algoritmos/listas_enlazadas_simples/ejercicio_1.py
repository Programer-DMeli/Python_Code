print("Listas enlazadas: ")
class Nodo:
    #Creamos un metodo constructor que tendra un dato que almacena el siguinete y el otro que referencia al siguiente nodo
    def __init__(self, numero):
        self.numero = numero  #Le damos un atributo que es el numero que se le dara 
        self.siguiente = None #Le damos un atributo que es el siguiente nodo y este es Null 

    
class LinkedList():
    def __init__(self):
        self.head = None #Creamos un atributo que es el primer nodo y este es Null

    def insertar_inicio(self, numero): #Funcion para insertar un nodo al inicio de la lista
        #creamos una intancia de nodo, es decir un objeto 
        new_nodo = Nodo(numero)
        if(self.head == None):
            self.head = new_nodo #Si la lista esta vacia, el nuevo nodo sera el primero
            return
        #Conectamos el nuevo nodo con la lista existente
        new_nodo.siguiente = self.head
        self.head = new_nodo
        
    def insertar_final(self, numero): #Funcion para insertar un nodo al final de la lista
        #para ello tenemos que recorrer la lista hasta el final y ahi insertar el nuevo nodo
        new_nodo = Nodo(numero) #creamos un objeto que recibe un argumento 
        if self.head == None: #Si la lista esta vacia, el nuevo nodo sera el primero
            self.head = new_nodo
            return
        #recorrer
        current = self.head #Creamos una variable que es el nodo actual
        while (current.siguiente):
            current = current.siguiente #Recorremos la lista hasta el final nodo por nodo
        
        current.siguiente = new_nodo #Insertamos el nuevo nodo al final de la lista
    
    #Creamos una funcion para imprimir la lista enlazada
    def imprimir(self):
        current = self.head #Creamos una variable que es el nodo actual
        while current:
            print(current.numero, end=" -> ") #imprimimos el numero del nodo
            current = current.siguiente #Recorremos el siguiente nodo

    def delete_inicio(self):
        if (self.head is None):
            print("No hay nada para eliminar")
            return
        self.head = self.head.siguiente


    def delete_final(self):
        #cuando no hay datos en la lista
        if(self.head is None):
            print("Lista vacia")
            return
        
        #Eliminar un dato cuando solo hay un node
        if(self.head.siguiente is None):
            self.head = None
            return
        #Eliminar recorriendo los nodos con un bucke while
        current = self.head
        while current.siguiente.siguiente:
            current = current.siguiente
        current.siguiente = None

    def insertar_posicion(self, posicion, numero):
        """
        Inserta un nuevo nodo en una posición específica de la lista enlazada.
        
        Explicación paso a paso:
        1. Creamos un nuevo nodo con el número que queremos insertar
        2. Si la lista está vacía, el nuevo nodo será la cabeza
        3. Si la posición es 0, insertamos al inicio
        4. Si no, recorremos la lista hasta la posición anterior a donde queremos insertar
        5. Conectamos el nuevo nodo con el nodo que estaba en esa posición
        6. Conectamos el nodo anterior con el nuevo nodo
        
        Parámetros:
            posicion: número entero que indica dónde insertar (0 = inicio)
            numero: el valor que queremos guardar en el nuevo nodo
        """
        
        # Paso 1: Creamos un nuevo nodo
        nuevo_nodo = Nodo(numero)
        
        # Paso 2: Si la lista está vacía, el nuevo nodo será la cabeza
        if self.head is None:
            self.head = nuevo_nodo
            return
        
        # Paso 3: Si queremos insertar al inicio (posición 0)
        if posicion == 0:
            nuevo_nodo.siguiente = self.head  # El nuevo nodo apunta al primer nodo
            self.head = nuevo_nodo  # El nuevo nodo ahora es la cabeza
            return
        
        # Paso 4: Recorremos la lista hasta la posición anterior
        # "actual" empieza en la cabeza (primer nodo)
        actual = self.head
        
        # Mientras haya siguiente nodo Y no lleguemos a la posición
        # usamos posicion-1 porque necesitamos estar UNO ANTES del lugar
        # donde queremos insertar
        contador = 0
        while actual is not None and contador < posicion - 1:
            actual = actual.siguiente  # Avanzamos al siguiente nodo
            contador += 1
        
        # Si llegamos al final de la lista antes de la posición,
        #插入amos al final
        if actual is None:
            # Aquí podríamos también lanzar un error o simplemente
            #插入ar al final de la lista
            print(f"La posición {posicion} es mayor que la longitud de la lista.")
            print("Insertando al final...")
            # Encontrar el último nodo y agregar ahí
            temp = self.head
            while temp.siguiente is not None:
                temp = temp.siguiente
            temp.siguiente = nuevo_nodo
            return
        
        # Paso 5: El nuevo nodo apunta al nodo que estaba después
        nuevo_nodo.siguiente = actual.siguiente
        
        # Paso 6: El nodo anterior ahora apunta al nuevo nodo
        actual.siguiente = nuevo_nodo

    def valor_existe(self, numero):
        """
        Verifica si un valor existe en la lista enlazada.
        
        Explicación paso a paso:
        1. Comenzamos desde el primer nodo (head)
        2. Recorremos la lista nodo por nodo
        3. Comparamos el valor del nodo actual con el número buscado
        4. Si coinciden, retornamos True (el valor existe)
        5. Si llegamos al final sin encontrarlo, retornamos False
        
        Parámetros:
            numero: el valor que queremos buscar en la lista
        
        Retorna:
            True si el valor existe, False si no existe
        """
        
        # Paso 1: Comenzamos desde la cabeza de la lista
        actual = self.head
        
        # Paso 2: Recorremos la lista mientras haya nodos
        while actual is not None:
            # Paso 3: Comparamos el valor del nodo actual con el número buscado
            if actual.numero == numero:
                # Paso 4: Si coinciden, el valor existe
                return True
            # Avanzamos al siguiente nodo
            actual = actual.siguiente
        
        # Paso 5: Si llegamos aquí, el valor no existe en la lista
        return False




#Llamamos a la clase LinkedList y le damos un nombre

lista = LinkedList()
lista.insertar_inicio(10)
lista.insertar_inicio(20)
lista.insertar_final(40)
lista.insertar_final(34)
lista.insertar_final(21)
lista.insertar_final(9)
print("Lista original:")
lista.imprimir()
print()

# PRUEBA: Insertar en posición específica
print("\n--- PRUEBA: Insertar 99 en posición 2 ---")
lista.insertar_posicion(2, 99)
lista.imprimir()
print()

print("\n--- PRUEBA: Insertar 100 al inicio (posición 0) ---")
lista.insertar_posicion(0, 100)
lista.imprimir()
print()

print("\n--- PRUEBA: Insertar 999 al final (posición muy grande) ---")
lista.insertar_posicion(100, 999)
lista.imprimir()
print()

# PRUEBA: Verificar si un valor existe en la lista
print("\n--- PRUEBA: Verificar si un valor existe ---")
print(f"¿Existe el valor 99? {lista.valor_existe(99)}")
print(f"¿Existe el valor 10? {lista.valor_existe(10)}")
print(f"¿Existe el valor 100? {lista.valor_existe(100)}")
print(f"¿Existe el valor 500? {lista.valor_existe(500)}")