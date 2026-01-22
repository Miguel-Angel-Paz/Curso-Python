#EXCEPTIONS HANDLING#
# Manejo de Errores cuantos menos tengamos mejor, per si que es cierto que podamos llegar a situaciones que no podamos controlar los errores o que por defecto tengamos que tener nuestro mecanismo de manejo de errores
# En todo tipo de programa van a existir bugs o errores, lo ultimo que quiero es que la aplicacion se muera o el programa se detenga

numberOne = 5
numberTwo = 1
numberTwo = "1"

# Try - Except, son palabras reservada del sistema cuando vamos a construir excepciones
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except:
    # Se ejecuta si se produce una excepcion
    print("Se ha producido un error")



# Try - Except - else
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except:
    print("Se ha producido un error")


else:# Opcional
    # Se ejecuta si NO se produce una excepcion
    print("La ejecucion continua correctamente")

finally:# Opcional
    # Se ejecuta siempre
    print("La ejecucion continua")




# Captura de Excepciones por tipo en este caso TypeError y ValueError

try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except ValueError:# ValueError
    # Se ejecuta si se produce una excepcion
    print("Se ha producido un ValueError")

except TypeError:# TypeError
    # Se ejecuta si se produce una excepcion
    print("Se ha producido un TypeError")



# Captura de la informacion de la excepcion

try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except ValueError as error:# Si nuestro programa falla con un tipo de error ValueError, vamos a tener una variable (error:) que ha captura la propia informacion de la excepcion
    # De alguna manera vamos a tener un objeto "error" y ese objeto "error", nos va a dar informacion para mostrarle al usuario como una alerta o a nosotros como programadores
    print(error)

except Exception as exception:# DEBERIA IR (except TypeError as error:), PERO SE DEJA COMO EJEMPLO SI PONEMOS EQUIVOCADAMENTE (except ValueError as error:) CON except Exception as exception: SE CUMPLE UNA EXCEPCION GENERICA
    print(exception) # SE CUMPLE Y SE MUESTRA UNA EXCEPCION GENERICA








