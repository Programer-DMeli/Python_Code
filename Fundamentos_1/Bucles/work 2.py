#practica de python con bucle for:


valor = 0
suma_total = 0

while valor < 10:
    numero = int(input("Ingresa su numero: "))
    suma_total += numero
    valor += 1
    print(f"LA SUMA ACTUAL ES: {suma_total}")
print(f"La suma total es: {suma_total}")

#Ejercicios con while:

fila = 0
while fila <3:
    columna = 0
    while columna <3:
        print("*", end=" ")
        columna += 1
    print()
    fila += 1

n = int(input("INgresa el numero: "))
x = 0
while x < n:
      x = x + 1
      for i in range(n):
        print("+", end="  ")
      print()
