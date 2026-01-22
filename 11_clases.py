### CLASSES ###
# La estructura de las clases en python NO se hacen con snake_case; Encanvio se realiza con camelCase La primera letra de cada palabra es Mayuscula sin espacios sin guiones todo junto
class MyPerson:
    pass #Se usa cuando quieres definir la estructura de una clase pero aún no quieres escribir su contenido.

print(MyPerson)
print(MyPerson())

class Person:
    def __init__(self, name, surname): # _init_ Palabra reservada del sistema nos sirve para crear lo que se llama un constructor de clase
        # self significa este objeto, siempre es el primer parámetro de un método de clase.
        # los valores que le llegan a la clase Person ahora si los he almacenado en self.name = name y self.surname = surname
        # def __init__(self Es una limitacion del propio leguaje para que sea capaz con self de guardar los valores (name) en la Propiedad (self.nameee)
        self.nameee = name  # Guarda el nombre dentro del objeto en la propiedad self.nameee y self.surnameee
        self.surnameee = surname
# Aqui he creado una persona              
my_person = Person("Miguel", "Paz")

print(my_person.nameee)
print(my_person.surnameee)


# Otra manera de como se puede ver o entender una clase moudred dice que las propiedades que estamos creando dentro de persona en el momento que se definen como self y le agregamos un valor PASAN A EXISTIR FUERA

class Person:
    def __init__(self):
        # Una Propiedad es self.name y self.surnameee
        self.name = "Miguel"
        self.surname = "Paz"

my_person = Person()
# Mas adelante en mi codigo quiero ver como se llama esa persona llamando a {my_person.name} y acceder al valor
print(f"{my_person.name} {my_person.surname}")



# Otra manera de crear una Clase Organizadamente exclusivo para informacion de Miguelito

# 1.Tenemos una clase persona
# 2.Que tiene un constructor de clase "def __init__(self"
# 3.Calculamos la Una Propiedad es self.name y self.surnameee
# 4.Aqui he creado una persona tambien conocido como instanciamos la clase le pasamos Miguel y Paz por separado
# 5.Estos 2 los junta f"{name} {surname}" y los almacena en una propiedad que se llama "".full_name ="
# 6. y despues yo dentro de mi clase puedo usar .fullname cuando me de la gana
# 7. llamo a my_person para imprimir




# 1.Tenemos una clase persona
class Person:
    # 2.Que tiene un constructor de clase "def __init__(self"
    def __init__(self, name, surname):
        # 3.Calculamos la Una Propiedad es self.name y self.surnameee 
        self.full_name = f"{name} {surname}"# 5.Estos 2 los junta f"{name} {surname}" y los almacena en una propiedad que se llama "".full_name ="
    #Esta persona tiene una funcion que es caminar yo dentro de la propia clase debo de llamar a la misma clase con self, ya que es la manera de acceder a todo lo que  tenga guardado dentro de self.fullname en este caso
    def walk (self):
        print(f"{self.full_name} esta caminando")# 6. y despues yo dentro de mi clase puedo usar .fullname cuando me de la gana
      
# 4.Aqui he creado una persona tambien conocido como instanciamos la clase le pasamos Miguel y Paz por separado
my_person = Person("Miguel", "Paz")
# Mas adelante en mi codigo quiero ver como se llama esa persona llamando a {my_person.name} y acceder al valor
print(my_person.full_name)
# 7. llamo a my_person para imprimir
my_person.walk()



# Continuacion exclusivo para informacion de Miguelito para que se vea mejor Tema con Alias y Otro personaje


class Person:
    
    def __init__(self, name, surname, alias = "Sin alias"):
        self.full_name = f"{name} {surname} ({alias})" # Ahora quiero que todos los Alias caundo los escriba esten en parentesis ({alias})
    
    def walk (self):
        print(f"{self.full_name} esta caminando")
      

my_person = Person("Miguel", "Paz")
print(my_person.full_name)
my_person.walk()

#Creamos otro personaje
my_other_person = Person("Luis", "Paz", "Tenicos Hidraulicos")
print(my_other_person.full_name)
my_other_person.walk() # Estoy llamando aqui a la funcion caminar para Luis Paz
my_other_person.full_name = "Hector de Leon El loco de los perros"# Tambien llamo al valor fullname y le estoy dando otro valor a full_name
print(my_other_person.full_name)

# El tipado es debil ahora digo yo que full_name ya noes una cadena de texto si no un numero entero
my_other_person.full_name = 666 # Se rompio donde era una cadena de texto pero ahora es un entero
print(my_other_person.full_name)