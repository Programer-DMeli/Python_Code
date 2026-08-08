#_-Ejercicios de FUNCIONES

def print_upper_texts(*texts):
    print(type(texts))
    for text in texts:
        print(text.upper())



#--Enviamos como parametro

print_upper_texts("hola", "mundo", "funciones")


#_--Programa que calcule el numero mayor:

numeros = [-100, -6, 89, 12, 13, 89, 90, 55, -1009] 
def numero_mayor(valor):
    v = valor[0] 
    for i in valor:
        if i >= v:
            v = i
    return v
print(numero_mayor(numeros))

#---Ejercicio de conversor:

def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


def fahrenheit_a_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

def km_a_millas(km):
    millas = km * 0.621371
    return millas


def millas_a_km(millas):
    km = millas / 0.621371
    return km

#---Validadacion de contraseña

#_-Debe validar min8 caracteres, una mayuscula, un numero, 

def validar_contraseña(contraseña):

    tamaño_contraseña = False
    tiene_mayuscula = False
    tiene_numero = False

    if len(contraseña) >= 8:
        tamaño_contraseña = True

    for caracter in contraseña:

        if caracter.isupper():
            tiene_mayuscula = True

        if caracter.isdigit():
            tiene_numero = True

    return tamaño_contraseña and tiene_mayuscula and tiene_numero



print(validar_contraseña(contraseña = "Estrella1"))
