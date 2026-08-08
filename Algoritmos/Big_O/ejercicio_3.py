import time
import matplotlib.pyplot as plt
def o_1(data):
    return data[0] # Acceso directo al primer elemento
def o_log_n(data, target):
    low, high = 0, len(data) - 1 # Búsqueda binaria
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
def o_n(data, target):
    for i in range(len(data)): # Recorre toda la lista
        if data[i] == target:
            return i
    return -1
def o_n2(data):
    count = 0
    for i in range(len(data)): # Compara cada elemento
        for j in range(len(data)): # con todos los demás
            if data[i] == data[j]:
                count += 1
    return count
# --- Medición ---
n_values = [1, 5, 10, 20, 50]
#n_values = [100, 500, 1000, 2000, 5000]
t_o1, t_log, t_n, t_n2 = [], [], [], []
for n in n_values:
    data = list(range(n))
    target = n - 1 # Peor caso: el último elemento

    start = time.perf_counter()
    for _ in range(1000): o_1(data) # Repetir para medir tiempos pequeños
    t_o1.append((time.perf_counter() - start) / 1000)

    start = time.perf_counter()
    for _ in range(1000): o_log_n(data, target)
    t_log.append((time.perf_counter() - start) / 1000)

    start = time.perf_counter()
    for _ in range(1000): o_n(data, target)
    t_n.append((time.perf_counter() - start) / 1000)

    start = time.perf_counter()
    o_n2(data) # O(n²) no necesita repetición
    t_n2.append(time.perf_counter() - start)
# --- Gráfica ---
plt.plot(n_values, t_o1, color='green', marker='o', label='O(1)')
plt.plot(n_values, t_log, color='blue', marker='o', label='O(log n)')
plt.plot(n_values, t_n, color='orange', marker='o', label='O(n)')
plt.plot(n_values, t_n2, color='red', marker='o', label='O(n²)')
plt.xlabel('Tamaño de n')
plt.ylabel('Tiempo (segundos)')
plt.title('Comparación de complejidades Big O')
plt.legend()
plt.tight_layout()
plt.show()