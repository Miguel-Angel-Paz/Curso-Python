### LIST - LLAMADA VECTOR Y/O MATRIZ DEPENDIENDO DEL LEGUAJE EN ESTE CASO LISTA###
# Ordenada, Acepta repetidos, Se puede modificar, Podemos añadir elementos y aceptamos duplicados la lista me puede servir
    


my_list = list()
my_other_list = []

print(len(my_list))

my_list = [35, 24, 62, 52, 30, 30, 17]

print(my_list)
print(len(my_list)) #Contar elementos

my_other_list = [35, 1.80, "Miguel", "Paz"]

print(type(my_list))
print(type(my_other_list))

print(my_other_list[0]) #Acceder a un elemento
print(my_other_list[1]) #Acceder a un elemento
print(my_other_list[-1]) #Acceder a un elemento
print(my_list.count(30)) #Contar elementos de la propia lista

ege, height, name, surname = my_other_list
print(name)


name, height, age, surname = my_other_list[2], my_other_list[1], my_other_list[0], my_other_list[3]
print(age) #Se asigna elementos a variables

print(my_list + my_other_list)#Concatena


my_other_list.append("Miguelato") #Insertra un elemento al final
print(my_other_list)


my_other_list.insert(1, "Rojo")#Inserta elemento en un indice especifico en este caso indice 1
print(my_other_list)

my_other_list[1] = "Azul"
print(my_other_list)

my_other_list.remove("Azul") #Remueve un elemento
print(my_other_list)

my_list.remove(30) #Remueve un elemento repetido en este caso EL PRIMERO QUE A ENCONTRADO
print(my_list)

print(my_list.pop()) #Elimina el ultimo elemento en este caso el 17
print(my_list)

my_pop_elelement = my_list.pop(2) #Desapilo el elemento numero 2 y lo estoy guardando en una variable "my_pop_elelement"
print(my_pop_elelement)
print(my_list)

del my_list[2] #Elimino elemento POR INDICE que no deseo 
print(my_list)

my_new_list = my_list.copy()#Lo que hagamos apratir de aqui cuando copia la lista

my_list.clear()
print(my_list) 
print(my_new_list)#No se ha borrado aunque halla borrado con clear por que se ha guardado en una variable

my_new_list.reverse()
print(my_new_list)#Imprime valores ordenados al reves

my_new_list.sort() #Ordena en orden de menor a mayor
print(my_new_list)


print(my_new_list[1:3])


my_list = ("Hola python")
print(my_list)
print(type(my_list))

