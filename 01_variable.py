# Variables
my_string_variable = "My String Variable"
print (my_string_variable)

my_int_variable = 5
print (my_int_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print (type(my_int_to_str_variable))

my_bool_variable = False
print (my_bool_variable)

# Concatenacion de variables en un print
print (my_string_variable, my_int_variable, my_bool_variable)


# Cosa rara de Moudred jajajaj sale 'NoneType' por que el primer print trae una funcion no un string
print(type(print (my_string_variable, my_int_variable, my_bool_variable)))

# Algunas Funciones precargadas del sistema python
print (len(my_string_variable))

# Concatenado
print ("Este es el valor de:", my_bool_variable)

# Variables en una sola linea. ¡Cuidado con abusar de esta sintaxis!
name, surname, alias, age = "Miguel", "Paz", "Thunder", 33
print ("Me llamo:", name, surname,". Mi edad es:", age, ". y mi alias es:", alias)

# Inputs
'''
name = input ("¿what is your name? ")
age = input ("¿How old are you? ")
print (name)
print (age)
'''

# Cambiamos su tipo
name = 35
age = "Miguel"
print (name)
print (age)

# Forzamos el Tipo de Dato
address: str = "Mi direccion"
address = True
address = 5
address = 1.5

print (type(address))

