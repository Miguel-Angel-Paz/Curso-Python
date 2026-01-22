#### Loops - BUCLE ###

# Bucle While Iteraciones infinitas


# Tengo un entero que vale 0
my_condition = 0

# Al while hay que pasarle una condision
while my_condition < 10:
    print(my_condition)
    # Esto es un valor que se esta auto incrementando
    my_condition += 2

#elif / Palabras clave como if o elif no admite un bucle while

else: # Negacion del while, else pertenece al while, En loops-Bucles el else es opcional por si se necesita la negacion del while
    print("Mi condision es mayor o igual que 10")

print("La ejecucion continua")


while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
       print("Se detiene la ejecucion")
       break # Hace detener la ejecucion en este caso en 15 y muestra el print o alerta que queramos visualizar

    print(my_condition)

print("La ejecucion continua")

# Bucle For Iteracion finita, este bucle se ejecutara por cada elemento que exista en la lista, en este caso la lista es una forma de interaccion para mostrar la funcion del FOR, en este caso hay 7 elementos

my_list = [35, 24, 62, 52, 30, 30, 17]  # Listados guardan elementos de uno en uno de forma ordenada                                                 

# Los elementos se deben relacionar y convertir a una (VARIABLE) que llamare en este caso "element" de mi lista, vector o matriz es lo mismo
for element in my_list:
    print(element)


my_tuple = (35, 1.77, "Miguel", "Paz", "Miguel") # Tuplas guardan elementos pero no se pueden retocar

for element in my_tuple:
    print(element)

my_set = {"Miguelito", "Paz", 34} # Sets guardan elementos que no estan repertidos

for element in my_set:
    print(element)

my_dict = {"Nombre":"Miguel", "Apellido":"Paz", "Edad":34, 1:"Python"} # Diccionario guardan elementos clave-valor

# El Bucle for pasa por cada uno de los elementos imprimiendo la claves pero con ".values()" puedo taer los valores del diccionario en este caso.
for element in my_dict.values()  :
    print(element)

my_dict = {"Nombre":"Miguel", "Apellido":"Paz", "Edad":34, 1:"Python"} # Diccionario guardan elementos clave-valor

# El Bucle for pasa por cada uno de los elementos imprimiendo la claves en este caso del diccionario.
for element in my_dict:
    print(element)
    if element == "Edad":
        break # Con break le decimos que cuando haya una clave "Edad" debe parar la ejecucion y ya no imprimiria (1:) solo imprimiria hasta ("Edad":) en el diccionario
        
# En el momento en que pasa por todos los valores y cuando finaliza de recorrer pasa a imprimir lo que esta en el else
else:
    print("El bucle for para mi diccionario ha finalizado")

print("La ejecucion continua")