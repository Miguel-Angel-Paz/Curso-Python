###Tuples###
# Acepta repetidos, ordenada, si queremos que sea inmutable, Una vez creada, no puedes agregar, borrar ni cambiar elementos, con una tupla podemos tener un buen recurso.

my_tuple = tuple() #Contructor de tupla
my_other_tuple = [] #Contructor de tupla

my_tuple = (35, 1.77, "Miguel", "Paz", "Miguel")
my_other_tuple = (35, 60, 30)

print(my_tuple)
print(type(my_tuple))

print(my_tuple[0]) #Accede a elementos de la tupla
print(my_tuple[-1])#Accede a elementos de la tupla

print(my_tuple.count("Miguel")) #Cuenta la cantidad de elementos
print(my_tuple.index("Paz")) #Nos dice en que indice en este caso el 1 esta el elemnto "Paz"
print(my_tuple.index("Miguel")) #Nos dice en que indice en este caso el 1 esta el elemnto "Paz"

#my_tuple[1] = 1.80 #Esto es un ERROR una tupla es inmutable no se puede agragar elementos

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

print(my_sum_tuple[3:6]) #Me muestra los elementos ('Paz', 'Miguel', 35)

my_tuple = list(my_tuple)#Se cambia la tupla a lista se mete en una variable para hacer eso, ademas para poder agragar elementos no es recomendable pero es por si en algun momento se necesita transformar tupla a lista para agregar elementos

print(type(my_tuple))

my_tuple[4] = "Miguelato"
my_tuple.insert(1, "Azul")
my_tuple = tuple(my_tuple) #se vuelve a tranformar de lista a Tupla se mete en una variable para hacer eso
print(my_tuple)
print(type(my_tuple))

#del my_tuple #Esto es un ERROR name 'my_tuple' is not defined
del my_tuple
#print(my_tuple) #Esto es un ERROR name 'my_tuple' is not defined

