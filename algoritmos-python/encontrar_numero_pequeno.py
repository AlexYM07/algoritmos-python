def el_mas_pequeno(lista):
    mas_pequeno = lista[0]
    for i in lista:
        if i < mas_pequeno:
            mas_pequeno = i
    return mas_pequeno

print(el_mas_pequeno([5, 3, 1, 8, 2]))