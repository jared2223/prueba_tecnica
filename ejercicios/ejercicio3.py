#ejercicio3: Implementar una función que reciba dos enteros inicio y fin, y devuelva una lista de pares de números primos gemelos dentro del rango.
import math

#funcion para saber si el numero es primo
def primo(num):
    if num < 2:
     return False
    
    for n in range(2, int(math.sqrt(num))+1):
         if num % n == 0:
             return False
         
    return True
   

#funcion para saber que sean primos gemelos
def primos_gem(inicio,fin):
    res =[]
    for num in range(inicio, fin + 1):
        #condicion: primero revisa que el segundo numero este dentro del rango 
        #si el mumero primo y el segundo mas dos es primo entonces guarda los pares
        if num + 2 <= fin and primo(num) and primo(num + 2):
           res.append((num,num+2))       

    #si la lista esta vacia devuelve un 0      
    if len(res) ==0:
     return 0
    
    return res


