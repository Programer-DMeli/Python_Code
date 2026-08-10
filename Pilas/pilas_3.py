"""Ejercicio 3"""
#Encontrar el minimo de una lista de números enteros.

class minstack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    

    def push(self, value):
        self.stack.append(value)
        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def get_min(self):
        return self.min_stack[-1]
    
pila = minstack()
pila.push(5)
pila.push(7)
pila.push(3)
pila.push(6)
pila.push(10)
pila.push(2)
print("El mínimo de la pila es:", pila.get_min())