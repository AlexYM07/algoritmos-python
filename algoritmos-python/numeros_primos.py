def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def numeros_primos(lista):
    lista_primos = []
    for i in lista:
        if es_primo(i):
            lista_primos.append(i)
    return lista_primos

print(numeros_primos([2, 3, 4, 5, 6, 7]))