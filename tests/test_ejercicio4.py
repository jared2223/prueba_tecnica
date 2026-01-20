from ejercicios.ejercicio4 import num_conbinacion

def test_ejemplo1():
    assert num_conbinacion([2,5,8,44,1,7], 9) is True

def test_ejemplo2():
    assert num_conbinacion([55,3,8,11,45,1], 12) is True

def test_ejemplo3():
    assert num_conbinacion([4,8,48,44,1], 11) is False