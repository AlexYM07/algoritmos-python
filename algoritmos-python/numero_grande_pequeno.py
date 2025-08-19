def mas_grande_pequeno(lista):
    mas_pequeno = lista[0]
    mas_grande = lista[0]
    for i in lista:
        if i < mas_pequeno:
            mas_pequeno = i
        if i > mas_grande:
            mas_grande = i
    return mas_pequeno, mas_grande

print(mas_grande_pequeno([4, 7, 1, 9, 3]))