
###SETS###
# No es ordenado, No acepta repetidos, Perfecto para eliminar duplicados y puede trabajar muy rapido con estructuras que no sean ordenadas



my_set = set()
my_other_set = {}

print(type(my_set))
print(type(my_other_set)) #Inicialmente nos dice que es un Dicccionario

my_other_set = {"Miguelito", "Paz", 34}
print(type(my_other_set))

print(len(my_other_set))

# print(my_other_set[2]) # No deja acceder a los elementos

my_other_set.add("Miguelato")
print(my_other_set) # UN SET NO ES UNA ESTRUCTURA ORDENADA


my_other_set.add("Miguelato")
print(my_other_set) # UN SET NO ADMITE REPETIDOS

print("Miguelito" in my_other_set) # Comprobamos si el elemento esta adentro del set
print("Angel" in my_other_set)

my_other_set.remove("Miguelito") # Quitamos 1 elemento en este caso Miguelito
print(my_other_set)

my_other_set.clear() # remueve los elementos comprobamos con un len
print(len(my_other_set)) #con len validamos que no hayan y evidenciamos que no existen elelemtos dentro del set


del my_other_set
#print(my_other_set) # Es un error por que eliminamos no solo los elelentos sino tambien la funcion SET

my_set = {"Miguelito", "Paz", 34}
my_list = list(my_set)
print(my_list)
print(my_list[0]) # Asi la cambiemos un SET en LISTA los elelemtos siguen EN DESORDEN; NO es recomendable pasar un set a lista ya que si queremos acceder a un elemento este siempre cambiaria y no accederiamos al mismo elemento siempre

my_other_set = {"Klotin", "Swift", "Python"}
my_new_set = my_set.union(my_other_set) #Emos creado un nuevo set que tiene todas las  3 propiedades de una variable y tres propiedades de otra variable "my_set y_other_set"
print(my_new_set)

my_new_set = my_set.union(my_other_set)
print(my_new_set.union(my_new_set).union(my_set.union({"JavaScript", "C#"}))) # No apararecen dobles por que en SETS no se duplican los elementos// con el SET {} si deja agregar otros elementos

print(my_new_set.difference(my_set)) # Con diferencia puedo extraer lo que no necesito y me va a imprimir el residuo