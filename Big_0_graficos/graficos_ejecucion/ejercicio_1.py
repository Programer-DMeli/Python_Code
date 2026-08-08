
"Documentacion:"
"#-- Gráfico del tiempo de procesamiento(y) versus los valores de n (X)."
"Utilizamos la libreria matplotlib para graficar el tiempo de procesamiento en función del tamaño de n. Se espera que el tiempo de procesamiento aumente linealmente con n, lo que indica una complejidad de O(n)."
"Esto se debe a que el bucle for recorre todos los elementos desde 1 hasta n, realizando una comparación en cada iteración para encontrar el número mayor."
import time
import matplotlib.pyplot as plt 

valores_n = [1, 10, 100, 1000, 10000, 100000, 1000000] 
t_ejecucion = [] 
for n in valores_n:
    inicio = time.perf_counter()  
    numero_mayor = 0 
    for i in range(1, n+1):
        if i > numero_mayor:
            numero_mayor = i
    fin = time.perf_counter() 
    temporizador = fin - inicio 
    t_ejecucion.append(temporizador)
    
    print(f"Para n = {n} el tiempo de ejecucion es: {temporizador:.6f} segundos")

labels = ['1', '10', '100', '1000', '10000', '100000', '1000000']
plt.plot(labels, t_ejecucion, color='blue',  marker='o', label="0(n)- bucle")
plt.xlabel("Tamaño  de n")
plt.ylabel("Tiempo de ejecucion en (segundos)")
plt.legend()
plt.title("Tiempos de ejecucion vs tamaño de n")
plt.tight_layout()
plt.show()



