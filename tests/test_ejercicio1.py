from ejercicios.ejercicio1 import cadena_invertida

def test_ejemplo1():
    entrada="hola soy una cadena"
    salida="aloh yos anu anedac"
    resul=cadena_invertida(entrada)
    assert resul==salida


def test_ejemplo2():
    entrada="Programando ando"
    salida="odnamargorP odna"
    resul=cadena_invertida(entrada)
    assert resul==salida


def test_ejemplo3():
    entrada="Concatenación"
    salida="nóicanetacnoC"
    resul=cadena_invertida(entrada)
    assert resul==salida