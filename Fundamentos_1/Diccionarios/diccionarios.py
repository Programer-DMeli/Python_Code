#---Direcciones

my_dict = dict()  #--Metodo 
my_other__dict = {} #--Literal mas rapido


my_other_dict = {"nombre": "Meliton", "Apellido":"Matrix", "edad":19}
my_dict = {"curso":"Python", 1: "Premium", "nivel":"Basico", "Lenguajes": {"Python", "Swift", "Kotlin"}, "costo": 10.00 }

 
#--Acceso a los elementos--------------------

print(len(my_dict))
print(len(my_other_dict))

#--Busquedas

print(my_dict[1]) #--or clave
print(my_dict["curso"]) #--Clave
indice = my_dict["Lenguajes"]
print(indice)

#--Insercion 

my_dict["Profesor"] = "Meliton Matrix" #--Agrega

my_dict["costo"]= 20.00 #--Modificar
print(my_dict)

del my_dict[1]
print(my_dict)

print(my_dict)

#__Operaciones--

print(my_dict.items()) #-Agrupa en partes

print(my_dict.keys()) #- Imprime solo las claves.
print(my_dict.values()) #-Valores

