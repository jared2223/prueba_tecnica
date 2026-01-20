#Ejercicio1: implementar una funcion que reciba una cadena de texto, la divida por espacios y devuelva cada palabra invertida respetando el orden de las palabras.


def cadena_invertida(texto: str) -> str:
    cadena = texto.split(" ") #divide la cadena por espacios
    cadena_inv =[]
    

    #ciclo paara recorrer la palabra
    for palabra in cadena:
        inv= palabra[::-1] #aqui se invierte la palabra
        cadena_inv.append(inv)

    frase=" ".join(cadena_inv)#se unen las palabras
    return frase