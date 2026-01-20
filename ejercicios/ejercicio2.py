#ejercicio2: Implementar una función que reciba un arreglo de números y retorne un nuevo arreglo conteniendo únicamente los números pares únicos (sin repetidos).

def arreglo_pares(arreglo):
    resp = []
    #ciclo para recorrer el arreglo
    for num in arreglo:
        #verifica que el numero sea par y que no se hay repetido 
        if num % 2 ==0 and num not in resp:
            resp.append(num)#unimos los numeros para que devuelva el arreglo par y sin repertir
    return resp