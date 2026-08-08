impar = 0
par = 0
numero = 5
while numero != 0:
    numero = int(input("Ingresa un valor o ingresa 0 para salir: "))
    if numero % 2 == 0:
        par += 1
    else:
        impar += 1

print(f"Hay {par} pares y hay {impar} numeros impares")

