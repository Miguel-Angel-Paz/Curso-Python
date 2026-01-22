####CONDITIONALS###
# Son Criterios de Aceptacion; Establece flujos de condision de nuestro codigo, es decir establecemos o decidimos si algo de nuestro codigo se va ejecutar o no


# Como iniciamos un condicional en python con la palabra reservada if
# Creamos una variable y le pondremos que es falsa o verdadera puede ser una maner a de iniciar nuestra condisional
my_condition = False

if my_condition: # En un contexto de Verdadero es lo mismo o algo rebundante si escribo en codigo que if my_condition = True a como esta escrito actualmente if my_condition:
    print("Se ejecuta la condicion del if")

# Creamos otra variable, con la intencion de que esa variable tenga un valor
my_condition = 5 * 5

#(SI SE CUMPLE LA CONDISION) Debemos ponerle una limitacion, obligamos a que comprube algo concreto
if my_condition == 10:
    print("Se ejecuta la condicion del SEGUNDO if")

# (SI NO SE CUMPLE LA CONDISION) Ahora tenemos un filtro o algo para cuando no se cumpla la condision !!!AQUI VAMOS!! MINUTO 6:14 YOUTUBE
if my_condition > 10 and my_condition < 20: # Se ejecuta la condicion del TERCER if
    print("Es mayor que 10 y menor que 20")

    # (if-elif) Es una condion externa, puntual, si no se cumple el if se cumple el elif y si no else, elif necesita una condision para funcionar si no se cumple el if pasa a validar el elif por la condision
elif my_condition == 25:
    print("Es igual 25")

#(SI NO SE CUMPLE LA CONDISION) Si NO se cumple del TERCER if; Has lo que tengo aqui "Es menor o igual que 10 o mayor que 20 o distinto de 25"
else:
    print("Es menor o igual que 10 o mayor que 20 o distinto de 25")
    

print("La ejecucion continua")



my_string = ""
# Lo que niego con el not debo acomodarlo en el print("Mi cadena de texto es vacia"), Si estamos negando que mi cadena de texo no sea vacia quiere decir que lo es osea "Es Vacia"
if not my_string:
    print("Mi cadena de texto Es Vacia") # NO vacio; Es Vacio

if  my_string == "Mi cadena de textoooo":
    print("Estas cadenas de texto coinciden")