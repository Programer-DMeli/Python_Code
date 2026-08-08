"""Ejercicio 1: Ejercicio de invertir palabras utilizando una pila (stack) en Python."""

#El ultimo en entrar en el primero en salir (LIFO)

#1.- Primero creamos una clase Pila
class Pila:
    def __init__(self):
        #Creamos una lista vacia para almacenar los elementos de la pila
        self.stack= []

    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False

    def push(self, elemento):
        #Agregamos un elemento a la pila
        self.stack.append(elemento)
    def pop(self):
        if not self.is_empty():
            #Eliminamos y devolvemos el ultimo elemento agregado a la pila
            return self.stack.pop()
        else:
            print("La pila esta vacia, no se puede hacer pop")

def invertir_cadena(cadena):
    stack = Pila()
    #Agregamos cada caracter de la cadena a la pila
    for caracter in cadena:
        stack.push(caracter)


    invertir = "-"
    #Sacamos cada caracter de la pila y lo agregamos a la cadena invertida
    while not stack.is_empty():
        invertir += stack.pop()

    return invertir

texto = input("Ingrese una cadena de texto para invertir: ")
resultado = invertir_cadena(texto)
print(f"La cadena invertida es: {resultado}")