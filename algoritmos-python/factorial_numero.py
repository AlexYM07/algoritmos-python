def factorial_numero(num):
    resultado = 1
    for i in range(1, num + 1):
        resultado *= i
    return resultado

print(factorial_numero(5))