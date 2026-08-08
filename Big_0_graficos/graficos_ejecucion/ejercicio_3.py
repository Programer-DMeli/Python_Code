import time
import matplotlib.pyplot as plt #Biblioteca que se usa para crear graficos. con alias Plt

#.-->Calcular el tiempo de procesamiento para un bucle los valores de x serán: 200, 400, 600, 800, …. Hasta 100 000.

valores_x = []
for i in range(200, 100001, 200):
    valores_x.append(i)
    
tiempo_procesamiento = []
for n in valores_x:
    #Inicio de temporizador
    inicio = time.perf_counter()
    for i in range(n):
        #Aqui va el codigo que se desea medir el tiempo de procesamiento
        pass #El pass sirve para que el bucle no este vacio
    #Fin de temporizador
    fin = time.perf_counter()
    tiempo_procesamiento.append(fin - inicio)
print(f"El tiempo de procesamiento fue: {tiempo_procesamiento[-1]:.6f} seg")
#Graficar los resultados#Generamos las etiquetas automaticamente convirtiendo a texto
plt.plot(valores_x, tiempo_procesamiento, color='green',  marker='o', label="0(n)- bucle")
plt.xlabel("Tamaño  de n")
plt.ylabel("Tiempo de ejecucion en (segundos)")
plt.legend()
plt.title("Tiempo de ejecucion vs tamaño de x ")
plt.tight_layout()
plt.show()