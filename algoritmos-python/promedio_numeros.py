def promedio_numeros(lista):
    suma = 0
    for i in lista:
        suma += i
    return suma / len(lista)

print(promedio_numeros([10, 20, 30]))