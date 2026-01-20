#ejercicio4: Implementar una función que reciba un arreglo de enteros y un número objetivo, y determine si existe alguna combinación de elementos (sin repetir valores) cuya suma sea igual al número objetivo.

def num_conbinacion(arreglo, objetivo):

    def busca(indice,suma_actual):
        if suma_actual == objetivo:
            return True
        if indice == len(arreglo):
            return False
        #tomar el numero
        res_si = busca(indice + 1, suma_actual + arreglo[indice]) 
        #no tomar el numero
        res_no = busca(indice + 1, suma_actual)

        return res_si or res_no
    return busca(0, 0)

        
