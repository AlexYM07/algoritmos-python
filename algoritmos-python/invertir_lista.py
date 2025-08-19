def invertir_lista(lista):
    lista_nueva = []
    for i in lista:
        lista_nueva.insert(0, i)
    return lista_nueva

print(invertir_lista([1, 2, 3, 4]))