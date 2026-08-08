
#Programa que calcula la suma de los elemnetos en una lista puede ser de cualquier tipo, ya se enteros, decimales, o strings , con la una funcion recursiva 
def sucesion(n):
    if n == 0:
        return 16
    if n == 1:
        return 17
    if n == 2:
        return  11
    
    return 6*sucesion(n-1) -7*sucesion(n-2) + 2 * sucesion(n-3)


n = int(input("Ingrese el valor de n: "))
resultado = sucesion(n)
print(f"El resultado de la sucesión para n={n} es: {resultado}")



