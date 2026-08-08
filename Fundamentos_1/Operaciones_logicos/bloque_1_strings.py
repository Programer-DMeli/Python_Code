#---String Operations
string_1 = "La conciencia Artificial se trata de tener criterio como ser humano"
string_2 = "La IA es el copiloto"

print(len(string_1))
print(len(string_2))

number1, number2 = 10, 20
print("El número 1 es {} y el número 2 es {}".format(number1, number2))
name, surname, age = "Juan", "Matrix", 19

print(f"Mi nombre es {name} {surname} y mi edad es {age}")
print("Mi nombre es %s %s y mi edad es %d" % (name, surname, age))

#---String Methods 

print(string_1.upper()) #-Mayusculas
print(string_1.lower()) #-Minisculas
print(string_1.title())  #--Capitalizar
print(string_1.center(30)) #---Centra
print(string_1.strip()) #---Quita espacios
print(string_1.replace("La", "El")) #---Reemplaza
print(string_1.split()) #---Separa en lista
print(len(string_1.split())) #---Cuenta elementos de la lista
print(string_1.startswith("La")) #---Empieza con
print(string_1.endswith("IA")) #---Termina con
print(string_1.count("a")) #---Cuenta caracteres
print(string_1.find("Artificial")) #---Busca posición (carácter en la cadena) 14     
print(string_1.index("Artificial")) #---Encuentra posición (carácter en la cadena) 14

#---Buscar posición de palabra en lista
lista = string_1.split() #--Sirve para dividir oraciones en partes que indicas, (espacios, comas)



#---Encuentra posición de palabra en la lista (devuelve 2)
print(lista.index("Artificial", 1)) #---Encuentra posición de palabra en la lista con rango
lista_string = ["Juan", "Matrix", "19"]
print(lista_string.index("Matrix")) #---Encuentra posición de elemento en la lista

print("La" == "El")


print(string_1.isalpha())