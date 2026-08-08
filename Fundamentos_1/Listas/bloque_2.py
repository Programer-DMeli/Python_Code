#--Ejercicio de Listas

first_list = () #--Es una tupla --> No se puede modificar

list_1 = [] #--Esta una lista vacia --> Se puede modificar
#-Declaras valores a las variables de la lista
first_list = [1, 2,  3, 5, 8, 9, 10]

print(len(first_list)) #---Cuenta elementos de la lista
print(first_list[0]) #---Imprime el primer elemento de la lista


#--Ah a esta lista se le puede agregar elementos de cualquier tipo
list_1 = [1, 2, 3, 3, 3, 4, 5, "Meliton", "Matrix", True, False]

print(type(first_list))
print(type(list_1))

#--Prueba de acceso a los elementos de la lista
print(first_list[-1])
print(list_1[1:8:2])
print(list_1.count(3))


#--Asignacion de valores a variables

info_list = ["Tecsup", 19, "Meliton", "Software"]

instituto, edad, nombre, carrera = info_list

print(f"Mi nombre es {nombre}")

print(list_1 + first_list) #-No se puede restar listas


#__Metodos de Listas

info_list.append("Python") #--Agrega un elemento al final de la Lista
print(info_list)

info_list.insert(1, "IA" ) #-Agrega un elemento en la posicion indicada
print(info_list) 

info_list[2] = "Data Science" #--Modifica el elemento en la posicion indicada
print(info_list) 

info_list.reverse()
print(info_list)

info_list.sort()
print(info_list)

print(info_list.pop())

print(info_list.pop(1))

print(info_list[1:3])


#_-----------Practice of Set

my_set = set() #--Se declara un set vacio
my_other_set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10} #--Se declara un set con elementos
print(my_other_set)

my_set = {21, 23, 3, 4, 90, 12, 23, 8, 9, 10}
#--Se observa que un set no tiene elementos repetidos, por lo que si agregamos un elemento que ya existe, no se agregará
my_set.add(1)
print(my_set)

#.-Un set es una estructura ordanada
my_set.add(11)
print(len(my_set))
print(my_set)

#--Busquedas
print(1 in my_set) #--True

#--Union de sets
print(my_set.union(my_other_set)) 

#--Interseccion de sets
print(my_set.intersection(my_other_set))

#--Diferencia de sets
print(my_set.difference(my_other_set))


