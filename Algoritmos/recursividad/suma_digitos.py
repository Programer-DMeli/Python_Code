#Calcular la suma de los dijitos de un numero entero positivo

def suma_digitos(n):
    if n < 10:
        return n
    else:
        #Para sumar los numeros n  tenemos que tener el claro que debemos de pasarlo a unidad, decena, centena
        #Para ello trabajamos con el sistema decimal base 10 
        return n % 10 + suma_digitos(n//10)  #El residuo de n % 10 nos dara la unidad 
num = int(input("Ingrese el valor de num: "))
print(suma_digitos(num))
