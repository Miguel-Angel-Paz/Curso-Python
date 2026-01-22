dic = {"nombre": "Miguel", "edad": 28}
print(type(dic))

print(dir(dict))



###DICCIONARIOS###
persona = {
"Nombre": ["Miguel", "Mario", "José", "Andres", "Jorge"],
"Edad": [25, 30, 35],
"Ciudad": ["Cali", "Bogotá", "Medellín"]
}                                                                                                                               


print(len(persona.keys())) # Se usa para saber cuántas (CLAVES-COLUMNAS) tengo

#Para saber cuántas filas (registros) tienes:Asumiendo que todas las listas tienen la misma longitud:

print(len(persona["Nombre"])) # Para saber cuántos (VALORES-FILAS) (registros) tengo





personas = [
{
"Nombre": "Miguel",
"Edad": 28,
"Ciudad": "Cali"
},
{
"Nombre": "Andrés",
"Edad": 32,
"Ciudad": "Bogotá"
},
{
"Nombre": "Jorge",
"Edad": 26,
"Ciudad": "Medellín"
},
{
"Nombre": "Luis",
"Edad": 75,
"Ciudad": "Pasto"
},
{
"Nombre": "Mayoma",
"Edad": 75,
"Ciudad": "Pasto"
}

]    
print(len(personas))



while True:
    try:
        numero = float(input("Ingresa un número: "))
        break
    except ValueError:
        print("⚠️ Error: Debes ingresar un número válido. Intenta otra vez.\n")

# Importamos el módulo colorama para usar colores
from colorama import Fore, Style

while True:
    try:
        numero = float(input("Ingresa un número: "))
        break
    except ValueError:
        print(Fore.RED + "⚠️ Error: Debes ingresar un número válido. Intenta otra vez.\n" + Style.RESET_ALL)

# Verificamos si es positivo, negativo o cero
if numero > 0:
    tipo = "positivo"
    color = Fore.GREEN
    emoji = "🟢"
elif numero < 0:
    tipo = "negativo"
    color = Fore.RED
    emoji = "🔴"
else:
    tipo = "cero"
    color = Fore.YELLOW
    emoji = "🟡"

# Verificamos si es entero o decimal
if numero == int(numero):
    forma = "entero"
else:
    forma = "decimal"

# Mostramos el resultado final con color y emoji
print(color + f"{emoji} El número es {tipo} y {forma}." + Style.RESET_ALL)










