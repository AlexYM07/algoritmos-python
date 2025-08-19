def numero_dado(lista, numero):
    veces_repetidas = 0
    for i in lista:
        if numero == i:
            veces_repetidas += 1
    return veces_repetidas

print(numero_dado([1, 2, 2, 3, 2], 2))