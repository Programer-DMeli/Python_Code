#Calculadora Cientific
#Autor: Carbajal
print("CALCULATOR CIENTIFICA")
import math

def menu():
    print( "--" * 20)
    print(" 1. Sumar, \n 2. Restar,\n 3. Multiplicar,\n 4. Dividir, \n 5. Potencia,\n 6. Raiz cuadrada,\n 7. Seno, \n 8. Coseno, \n 9. Logaritmo Natural, \n 0. Salir")
    print("--" * 20)
def pedir_numero(mensaje="Ingrese un numero: "):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida, por favor ingresa un número válido.")
def pedir_numbers():
    a = float(input("Ingresa el primer numero como ejemplo: "))
    b = float(input("Ingresa el segundo numero como ejemplo: "))
    return a, b
def sumar(a, b): print(f"La suma de {a} y {b} es: {a + b}")
def restar(a, b): print(f"La resta de {a} y {b} es: {a - b}")
def multiplicar(a, b): print(f"La multiplicación de {a} y {b} es: {a * b}")
def dividir(a, b):
    if b != 0 and a != 0:
        print(f"La división de {a} y {b} es: {a / b}")
    else:
        print("No se puede dividir por cero.")
def potencia(a, b): print(f"{a} elevado a {b} es: {a ** b}")
def raiz_cuadrada(a):
    print(f"La raíz cuadrada de {a} es: {math.sqrt(a) if a >= 0 else 'No difinido'}")
def seno(a): 
    print(f"El seno de {a} con radianes es: {math.sin(math.radians(a))}")
def coseno(a):
    print(f"El coseno de {a} con radianes es: {math.cos(math.radians(a))}")
def logaritmo_natural(a):
    print(f"El logaritmo natural de {a} es: {math.log(a) if a > 0 else 'No definido'}")
    

operaciones = {
    1: lambda: sumar(*pedir_numbers()),
    2: lambda: restar(*pedir_numbers()),
    3: lambda: multiplicar(*pedir_numbers()),   
    4: lambda: dividir(*pedir_numbers()),
    5: lambda: potencia(*pedir_numbers()),
    6: lambda: raiz_cuadrada(pedir_numero("Ingrese el numero: ")),
    7: lambda: seno(pedir_numero("Ingrese el angulo en grados: ")),
    8: lambda: coseno(pedir_numero("Ingrese el angulo en grados: ")),
    9: lambda: logaritmo_natural(*pedir_numero("Ingrese el numero: ")),
}
def calculadora_cientifica():
    while True:
        menu()
        try:
            opcion = int(input("Ingresa la opción deseada: "))
        except ValueError:
            print("Opción inválida, por favor ingresa un número del 0 al 9.")
            continue
        if opcion == 0:
            print("Saliendo del programa...")
            break
        elif opcion in operaciones:
            operaciones[opcion]()
        else:
            print("Opcion invalida, por favor ingresa un número del 0 al 9.")
        print("--" * 20)
if __name__ == "__main__":
    calculadora_cientifica()
#Fin del programa
