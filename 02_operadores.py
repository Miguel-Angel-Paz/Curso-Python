
### Operadores Aritmetricos ###

print (3 + 4)
print (3 - 4)
print (3 * 4)
print (3 / 4)
print (10 % 4)
print (10 // 4)
print (2 ** 3)

print ("Hola " + "Python " + "¿Que tal?")
print ("Hola " + str(5))
print ("Hola " * 5)
print ("Hola " * (2 ** 3))


# Convirtiendo un float-Decimal a un Entero
my_float = 2.5 * 2
print ("Hola " * int(my_float))


### Operadores Comparativos ###
print (3 > 4)
print (3 < 4)
print (3 >= 4)
print (3 <= 4)
print (3 == 4)
print (3 != 4)
print (3 > 4 == 2)

print ("Hola" > "Python")
print ("Hola" < "Python")
print ("Hola" >= "Python")
print ("Hola" >= "Zola")
print ("aaAa" <= "AAAA") # Es False Porque Python compara cadenas carácter por carácter usando el orden del código ASCII, no el orden alfabético tradicional que usamos los humanos.
print ("aaaa" <= "abaa") # Ordenacion Alfabetica por ASCII
print (len("aaaa") >= len("bbbb"))
print ("aaaa" >= "bbbb")
print ("Hola" <= "Python")
print ("Hola" <= "Zola")
print ("Hola" >= "Zola")
print ("Hola" == "Python")
print ("Hola" != "Python")


### Operadores Logicos ###

print (3 > 4 and "Hola" > "Python") 
print (3 > 4 or "Hola" > "Python")
print (3 < 4 and "Hola" < "Python")
print (3 < 4 or "Hola" > "Python")
print (3 < 4 or ("Hola" > "Python" and 4 == 4))
print (3 > 4)
print (not (3 > 4))

