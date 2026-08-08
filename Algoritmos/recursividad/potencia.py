def potencia(x, n):
    # Base case
    if n == 0:
        return 1
    # Recursive case
    return x * potencia(x, n-1)

base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese un valor: "))
print(potencia(base, exponente))