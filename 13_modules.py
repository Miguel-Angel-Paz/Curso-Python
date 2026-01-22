### MODULES ###
# Es una serie de operaciones y de utilidades que intenten resolver problemas con alguna relacion
# Con la palabra reservada import podemos acceder a los ficheros cada uno de los (.PY) (SE CREA FICHERO ADICIONAL my_module.py PARA ESTE EJEMPLO)
# Podemos importar todo el modulo o propiedades concretas del modulo o podemos importarlas e incluso renombrarlas


# Modulos que nosotros definimos
import my_module

my_module.sumValue(5, 3, 1)
my_module.printValue("Hola Python!")

# Otra manera de importar Modulos que nosotros definimos

from my_module import sumValue, printValue

sumValue(5, 3, 1)
printValue("Hola Python!")



# Modulos creados por el sistema 

# Tiene modulos internos, operaciones que nos pueden ayudar en este caso el numero de "pi"
import math 

print(math.pi) # Valor de pi daria 3.141592653589793
print(math.pow(2, 8)) # Potecia de 2 elevado a la 8 daria 256

# Otra manera de importar Modulos creados por el sistema 

from math import pi 
#Ya estamos accediendo directamente a este valor por que estamos yendo por justo por algo que tenemos dentro de ese modulo
print(pi)

from math import pi as PI_VALUE # as PI_VALUE es un especie de alias
# Quiero darle un nombre muy concreto a el valor o funcion que estoy importando
print(PI_VALUE)

# Razon por que le doy un alias por que quisas para mi programa queda mas facil interpretar esto, o quede representado en una forma visual o mas inteligible



