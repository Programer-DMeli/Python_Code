"""Balanceo de paréntesis
Problema
Verificar si: ((())) es correcto.

y detectar errores como: (()))"""

class stack:
    def __init__(self):
        self.pila = []

    def is_empty(self):
        return len(self.pila) == 0
    def push(self, elemento):
        self.pila.append(elemento)

    def pop(self):
        if not self.is_empty():
            resultado = self.pila.pop()
            return resultado
        else:
            print("La pila esta vacia, no se puede hacer pop")

def balanceo_parentesis(cadena):
    pila = stack()
    for caracter in cadena:
        if caracter == "(":
            pila.push(caracter)
        elif caracter == ")":
            if pila.is_empty():
                return False
            else:
                pila.pop()
    return pila.is_empty()

print(balanceo_parentesis("((()))"))
print(balanceo_parentesis("(()))"))