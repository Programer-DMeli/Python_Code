

while True:
    print("------Mini calculadora----")
    print("Ingrese las siguintees opciones: 1.- Para continuar, 2.- Para salir")
    Opccion = int(input("Ingrese la opccion: "))
    if Opccion == 2:
        print("Saliendo del Programa...")
        break
    elif Opccion == 1:
        print("Continuando con el programa...")
        num1 = int(input("Ingresa un numero: "))
        num2 = int(input("Ingresa el siguiente numero: "))
        suma = num1 + num2
        resta = num1 - num2
        if num2!= 0 and num1 !=0:
            multiplicacion = num1 * num2
            if num2!= 0 and num1 != 0:
                    division = num1 / num2
            else: 
                division = "No se puede dividir por cero, Ingrese otro valor"
        else: 
            multiplicacion = "No se puede multiplicar por cero, Ingrese otro valor"
    print(f"La suma es: {suma}, \n la resta es: {resta},\n la multiplicación es: {multiplicacion}, \n la división es: {division}")
            

