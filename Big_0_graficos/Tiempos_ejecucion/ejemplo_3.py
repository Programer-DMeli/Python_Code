
#Notacion Big O(n^2) --> tiempo cuadratico

import time
import matplotlib.pyplot as plt 

#tamaño de entrada
valores_n = [500, 1000, 1500, 2000, 2500]
tiempo_ejecucion = []

#Utilizamos el for como director que entregara valores_n al motor cuadratico para que este pueda ejecutarse el tamaño de n datos
for n in valores_n:

    inicio = time.perf_counter()
    contador = 0
    for i in range(n): #la damos el valor de n para que este ejecute la cantidad de veces que le entregara el for exterior
        for j in range(n): #Este funcionara como un reloj, solo cuando se termine de ejecutarse saldra al exterior a iterar
            contador += 1

    fin = time.perf_counter()
    tiempo_vuelta = fin - inicio #Al se time.perf.counter un temporizador esta funciona a partir del relof de la maquina y empieza cadd
    #vez que de ejecuta este codigo, particularme esta linea de codigo resta el momento el que empieza este tiempo de ejecucion. 

    tiempo_ejecucion.append(tiempo_vuelta)
    #Imprimimos el valor que obtendremos despues de desarollar un aloritmo de tiempo cuadratico 
    print(f"para n={n} hay vueltas totales {contador} en un tiempo de {tiempo_vuelta:.4f} seg")

#Desarrollamos el codigo para imprimir el grafico
plt.plot(valores_n, tiempo_ejecucion, color='black', marker = 'o', label="O(n^2) - Bucle aninado")
#titulo del eje x
plt.xlabel("Tamaño de n")
#titulo del eje Y
plt.ylabel("Tiempo en seg")
plt.legend()
plt.title("Tiempo de ejecucion de algoritmo O(n^2)")
plt.tight_layout()
#Linea par ver el algoritmo
plt.show()
