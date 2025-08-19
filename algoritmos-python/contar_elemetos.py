# esta funcion hace que cuente los elementos que cumplen ciertas condiciones 
# condiciones :  mayor que 10 , pares e impares
def contar_elementos(lista):
    mayor_10 = 0
    pares = []
    impares = [] 
    for i in lista:
        if i > 10:
            mayor_10 +=1
        
        if i % 2 == 0:
            pares.append(i)
        else:
            impares.append(i)
    
    return f'La cantidad de numeros mayores a 10: {mayor_10}. Numeros pares: {pares} y los numeros impares: {impares}'

print(contar_elementos([4, 11, 9, 25, 3]))