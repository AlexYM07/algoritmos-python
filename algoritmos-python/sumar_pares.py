def suma_de_pares(lista):
    suma = 0
    for i in lista:
        if i % 2 == 0:
            suma += i
    return suma

print(suma_de_pares([1, 2, 3, 4, 5]))