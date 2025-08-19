def suma_pares_impares(lista):
    suma_pares = 0
    suma_impares = 0
    for i in lista:
        if i % 2 == 0:
            suma_pares += i
        else:
            suma_impares += i
    return suma_pares, suma_impares

print(suma_pares_impares([1, 2, 3, 4, 5]))