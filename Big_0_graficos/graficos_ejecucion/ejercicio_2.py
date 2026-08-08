"Documentacion:"
"Este ejercicio es de complejidad O(n) y consiste en calcular el tiempo de procesamiento para un bucle simple, los valores de n serán: 10^2, 10^3, 10^4, 10^5 hasta 10^i. Donde i va desde 1 hasta n y n es un número dado."

import time
import matplotlib.pyplot as plt



limite_n = 8
valores_n = []
for i in range(2, limite_n+1): # el valor de i va desde 2 hasta el valor de n
   valor = 10**i
   valores_n.append(valor)

t_ejecucion = [] 
for n in valores_n:
    suma_pares = 0 #Acumulador que guardara la suma de pares

    inicio = time.perf_counter()  #Inicio el temporizador
    
    for i in range(1, n+1):
        #condicional simple que suma_pares
        if i % 2 == 0:
            suma_pares += 1
     
    fin = time.perf_counter() 
    temporizador = fin - inicio 
    t_ejecucion.append(temporizador) 

print(f"Para tamaño = {n} El tiempo de ejecucion es: {t_ejecucion[-1]} segundos")

labels = [f"10^{i}" for i in range(2, limite_n +1)] #Generamos las etiquetas automaticamente convirtiendo a texto
plt.plot(labels, t_ejecucion, color='blue',  marker='o', label="0(n)- bucle")
plt.xlabel("Tamaño  de n")
plt.ylabel("Tiempo de ejecucion en (segundos)")
plt.legend()
plt.title("Tiempos de ejecucion vs tamaño exponencial de n")
plt.tight_layout()
plt.show()



