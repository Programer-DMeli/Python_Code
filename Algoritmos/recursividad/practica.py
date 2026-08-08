
#Programa que guarda lo numeros de factorial en una lista 

#Suma de digitos list

list_fibonacci = []

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n -2)

n = int (input("Ingresa un valor para number: "))
for i in range(n):
    list_fibonacci.append(fibonacci(i)) 
print(f"Fibonacci recursivo de {n}, son {list_fibonacci}")
