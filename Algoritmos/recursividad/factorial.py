#La recursividad es una funcion que se llama asi misma. 
##--- 

#-- Factorial function 

#def factorial (n):
    #if n == 0:
        #return 1
    #else:
        #return n * factorial(n-1)
    
#factorial(5)

#n = int(input("Ingresa un valor numerico: "))
#print(factorial(n))

#Programa que calcula el factorial de manera RECURSIVA y guardarlo en una lista y imprimirlo
list_factorial = []

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)
    
number = int(input("Ingresa un valor para number: "))
contador = 0
while contador <= number:
    list_factorial.append(factorial(contador))
    contador += 1
print(f"Factoriales recursivos de {number}, son {list_factorial}")