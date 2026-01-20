from ejercicios.ejercicio2 import arreglo_pares

def test_ejemplo1():
    assert arreglo_pares([2,7,9,12,33,15,22,12,4])==[2,12,22,4]

def test_ejemplo2():
    assert arreglo_pares([1,2,3,4,5,6,7,2,4,6,8,6])==[2,4,6,8]
     