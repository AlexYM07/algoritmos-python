def mayores_que_valor(lista, valor):
    cantidad = 0
    for i in lista:
        if i > valor:
            cantidad += 1
    return cantidad

print(mayores_que_valor([4, 11, 9, 25, 3], 10))