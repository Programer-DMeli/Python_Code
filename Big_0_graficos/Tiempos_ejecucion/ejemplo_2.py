import time
import matplotlib.pyplot as plt #Biblioteca que se usa para crear graficos, tiene un alias llamado plt

n_values = [10**5, 10**6, 10**7] ## valores de n
t1_list = []
t2_list = []  
for n in n_values: #Tomemos este bucle como el director que entregra el valor de n al blucle interior 
    #first solution o(n) tiempo lineal
    start = time.perf_counter() #esto funciona como un temporizador 
    s = 0
    for i in range(n+1): #El bucle interior recive el valor de n del bucle exterior para hacer esa cantidad de vueltas
        s += i
    t1_list.append(time.perf_counter() - start)
    #second solution o(1)- tiempo constante
    start = time.perf_counter() 
    s = n * ((n+1)/2) 
    t2_list.append(time.perf_counter() - start)

print(f"El tiempo de ejecucion fue: {t1_list[-1]} segundos")
print(f"El tiempo de ejecucion fue: {t2_list[-1]} segundos")

labels = ['10^5', '10^6', '10^7']
plt.plot(labels, t1_list, color='red',  marker='o', label="0(n)- bucle") #Dibuja la linea para O(n)
plt.plot(labels, t2_list, color='green', marker='o',  label="0(1)- formula gauss") #Dibuja la linea para O(1)
plt.xlabel("Tamaño  de n") # Es la etiqueta del eje x
plt.ylabel("Tiempo (segundos)") # Es la etiqueta del eje y
plt.legend()
plt.title("Timpos de ejecucion real  hasta n = 10^7")
plt.tight_layout()
plt.show()











    
    
