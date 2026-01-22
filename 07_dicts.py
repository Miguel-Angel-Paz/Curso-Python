###Diccionarios###
# Úsalo cuando necesitas guardar datos en forma de clave : valor, Acceso rápido, Muy organizado, Perfecto para buscar datos por nombre (clave)
# Ejemplos:Datos de una persona, Producto y su precio, Registro de estudiantes


my_dict = dict()
my_other_dict = {}

print(type(my_dict))
print(type(my_other_dict))

my_other_dict = {"Nombre":"Miguel", "Apellido":"Paz", "Edad":34, 1:"Python"} # En diccionarios se les dice {"Clave":"Valor"}

my_dict = {"Nombre":"Miguel",
           "Apellido":"Paz",
           "Edad":34,
           "Lenguajes":{"Python", "swift", "kotlin"},
           1:1.80
           } # {"Clave":"Valor"}


print(my_other_dict)


print(len(my_other_dict)) # Cuenta las (CLAVES-COLUMNAS) que hay dentro del diccionario
 
print(len(my_dict)) 
print(len(my_dict["Apellido"])) # Cuenta (LA CANTIDAD DE CARACTERES) que tiene el valor de la clave Apellido en este caso su valor Paz tiene 3 caracteres
print(my_dict["Apellido"]) # De esta manera podemos (ACCEDER AL VALOR DE UNA CLAVE) verlo en consola

my_dict["Nombre"] = "Angel" # (PODEMOS CAMBIAR LOS ENCABESADOS) Si cojemos esta clave y la igaulamos a un nuevo valor actualizariamos la clave por Angel
print(my_dict["Nombre"])


print(my_dict[1]) # De esta manera podemos (ACCEDER AL VALOR DE UNA CLAVE) para verlo en consola


my_dict["Calle"] = "Calle de la Escopeta" # De esta manera podemos agregar Claves y valores a un diccionario creado
print(my_dict)


del my_dict["Calle"] # Eliminar un solo elemento de nuestro diccionario
print(my_dict) 

print("Paz" in my_dict) # FALSE Para Comprobar un elemento en un diccionario lo encontraremos por CLAVE NO POR VALOR
print("Apellido" in my_dict) # TRUE Para Comprobar un elemento en un diccionario lo encontraremos por CLAVE NO POR VALOR

print(my_dict["Apellido"]) #Si queremos acceder a un elemento en diccionarios


print(my_dict.items()) # Nos retorna Claves y Valores
print(my_dict.keys()) # Nos retorna Claves 
print(my_dict.values()) # Nos retorna Valores



my_list = ["Nombre", 1, "Piso"]
my_new_dict = dict.fromkeys((my_list)) # Se hace lo mismo de diferentes maneras
print(my_new_dict)
my_new_dict = dict.fromkeys(("Nombre", 1, "Piso")) # Se hace lo mismo de diferentes maneras
print(my_new_dict)

my_new_dict = dict.fromkeys((my_dict)) # Me puedo traer todas las claves o columnas de un diccionario en blanco, para luego meterle los valores que necesite
print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict, "Miguelato") # Puedo (INGRESAR) el valor que se va a (DUPLICAR) Miguelato en todas las (CLAVES)
print(my_new_dict)

my_values = my_new_dict.values()
print(type(my_values))


print(my_new_dict.values())
print(list(dict.fromkeys(list(my_new_dict.values())))) # Creamos un diccionario de las Keys_Claves de un diccionario de sus valores que es una lista, osea un diccionario lo paso a una lista con (".keys" - traigo en lista a sus claves) y con (.value - me traigo sus valores) DEBES DE CAMBIAR (.KEYS POR .VALUES) O VISEVERSA SEGUN LO QUE NECESITES
print(tuple(my_new_dict)) # Mi nuevo diccionario lo paso a una tupla
print(set(my_new_dict)) # Mi nuevo diccionario lo paso a una diccionario


