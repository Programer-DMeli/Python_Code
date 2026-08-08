print("Ingresa tres numeros para saber cual de ellos es el mayor, el intermedio y el menor ")
while True:
    print("Igresa una de estas opciones 1 para continuar o 0 para salir:")
    salir = int(input("Ingresa:  "))
    if salir == 0:
        print("Saliendo del programa...")
        break
    elif salir == 1:
        print("Continuando con el programa...")
        # Solicitar los tres números al usuario
    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingrea el segundo numero: "))
    num3 = int(input("Ingresa el tercer numero: "))


    for num in (num1, num2, num3):
        max_num = max(num1, num2, num3)
        min_num = min(num1, num2, num3)
    print(f"El numero mayor es: {max_num}, el numero menor es: {min_num}")
    print("Entre los tres numeros el numero intermedio es: ")
    if (num1 != max_num and num1 != min_num):
        print(num1)
    
    elif (num2 != max_num and num2 != min_num):
        print(num2)
    
    elif (num3 != max_num and num3 != min_num):
        print(num3)
    elif num > 0 and num2 > 0 and num3 > 0:
        num_intermedio = (num1 + num2 + num3) - (max_num + min_num)
        print(f"La diferencia entre los numeros max, min - el total es: {num_intermedio}")
    else: 
        print("Los numeros deben ser positivos")
    