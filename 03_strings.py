### String ###

my_string = "My String"
my_other_string = 'My Otro String'

print(len(my_string)) #Sirve para contar cuántos elementos tiene una estructura de datos
print(len(my_other_string))

print(my_string +" "+ my_other_string)

my_new_line_string = "Este es un string\ncon salto de linea"
print (my_new_line_string)

my_tab_string = "\tEste es un string con tabulacion"
print (my_tab_string)

my_scape_string = "\tEste es un string \n escapado"
print (my_scape_string)

#Formateo de cadena de texto

name, surname, age = "Miguelito", "Angelito", 333

print("Mi nombre es {} {} y mi edad es {}".format (name, surname, age))
print("Mi nombre es %s %s y mi edad es %s" % (name, surname, age))
print("Mi nombre es " + name + " " + surname + " y mi edad es " + str(age))
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

#Desempaquetado de Caracteres
language = "Python"
a, b, c, e, f, g = language
print(c)
print(g)

#Division
language_slice = language[1:3]
print(language_slice)

language_slice = language[1:]
print(language_slice)

language_slice = language[-2]
print(language_slice)

language_slice = language[0:6:2] ######QUEDA PENDIENTE DE ENTENDER EN EL MINITO 2:53 DEL VIDEO#######
print(language_slice)


#Reverse
reversed_language = language [::-1]
print(reversed_language)








