
class Cola:
	def __init__(self):
		self.items = []

	def esta_vacia(self):
		return len(self.items) == 0

	def encolar(self, item):
		self.items.append(item)

	def desencolar(self):
		if self.esta_vacia():
			raise IndexError("La cola está vacía")
		return self.items.pop(0)

	def frente(self):
		if self.esta_vacia():
			raise IndexError("La cola está vacía")
		return self.items[0]

	def tamano(self):
		return len(self.items)
## Dividimos la cola en 2 colas aparte uno para elementos impares y otro para elemetos impares

	def __str__(self):
		return ' <- '.join(str(item) for item in self.items)
# Ejemplo de uso básico
if __name__ == "__main__":
	cola = Cola()
	cola.encolar(1)
	cola.encolar(2)
	cola.encolar(3)
	print("Elementos en la cola:")
	for item in cola.items:
		print(item)
	
	



