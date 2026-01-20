from ejercicios.ejercicio3 import primos_gem

def test_ejemplo1():
    assert primos_gem(0,10) == [(3,5),(5,7)]

def test_ejemplo2():
    assert primos_gem(100,150) == [(101, 103), (107, 109), (137, 139)]

def test_ejemplo3():
    assert primos_gem(700, 800) == 0