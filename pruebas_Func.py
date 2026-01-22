#Funciones

def saludar(nombre):
    print("Hola", nombre)
    
saludar("Miguel")
saludar("Ana")


def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print(resultado)


def calcular_descuento(precio, porcentaje):
    descuento = precio * (porcentaje / 100)
    total = precio - descuento
    return total
pago = calcular_descuento(100000, 20)
print(pago)


def es_mayor(edad):
    if edad >= 18:
        return True
    else:
        return False
print(es_mayor(20))  # True
print(es_mayor(16))  # False





