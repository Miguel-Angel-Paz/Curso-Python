### FUNCTIONS ###

#Funcion simple

def my_functions():
    print("Esto es una funcion")

my_functions()
my_functions()
my_functions()

# Funcion que recibe parametros None-(No devuelve valores)

def sum_two_values (first_value, second_value):
    print (first_value + second_value)

sum_two_values(5,7)
sum_two_values(54754,71231)
sum_two_values("5","7")
sum_two_values(1.4,5.2)

# Ejemplo 1 Funciones con return devuelve valores
def sum_two_values_with_return (first_value, second_value):
    return  first_value + second_value

my_result = sum_two_values(1.4,5.2)
print(my_result)

my_result = sum_two_values_with_return(10, 5)
print(my_result)

#Ejemplo 2 Mas bonito Creo una funcion (my_sum =), le pongo este valor (first_value + second_value), una funcion puede tener las lineas que queramos

def sum_two_values_with_return (first_value, second_value):
    my_sum = first_value + second_value
    return my_sum

my_result = sum_two_values(1.4,5.7)
print(my_result)

my_result = sum_two_values_with_return(10, 4)
print(my_result)


# la (f) en el print accede a los valores y los formatea para que no imprima una cadena de texto {name} {surname}

def print_name (name, surname):
    print(f"{name} {surname}")
# en caso de que esten desorganizadas las string en relacion a los parametros de la funcion se debe poner
print_name(surname = "Paz", name = "Miguel")



#Un valor por defecto puedo llamar o sin ese parametro en el ejemplo de arriba si yo no le pasaba ese parametro se vetaba por que si necesitas 2 parametros no los estas llamando, pero ahora no importa si no le pasa el alias yo ya tengo un valor por defecto para el alias  
def print_name_with_default (name, surname, alias = "Sin alias"):
    print(f"{name} {surname} {alias}")

print_name_with_default("Miguel", "Paz")
print_name_with_default("Miguel", "Paz", "Micho")


# Con (*) tengo un numero de prametros dinamico
def print_text(*text):
    print(text)

print_text("Hola", "Python", "Micho")
print_text("Hola")

#for en funciones
def print_text(*text):
    for text in text:
        print(text)

print_text("Hola", "Python", "Micho")
print_text("Hola")

# Pasar a mayusculas con (.upper)
def print_upper_text(*text):
    for text in text:
        print(text.upper())

print_upper_text("Hola", "Python", "Micho")
print_upper_text("Hola")