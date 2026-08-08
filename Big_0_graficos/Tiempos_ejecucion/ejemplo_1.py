###--Algoritmos---###

#-- Ejercicio 1: Suma de n numeros naturales
import time

n = 10**8

#firs solution o(n)--Tiempo lineal en Big O

start = time.perf_counter() #--comienza a contar el tiempo

suma = 0
for i in range(n+1): 
    suma += i
t1 = time.perf_counter() - start 
#--perf_counter() devuelve el tiempo en segundos desde un punto fijo en el pasado, y al restar el tiempo inicial obtenemos el tiempo transcurrido.


#second solucion o(1) -- Tiempo constante en Big O
start = time.perf_counter()
suma = n*((n+1)/2) #Usando la formula de Gauss
t2 = time.perf_counter() - start

print(f" o(n) bucle: {t1:.6f} segundos")
print(f" o(1) formula: {t2:.6f} segundos")
print(f"Diferencia: {t1/t2:.0f}x mas lenta")







