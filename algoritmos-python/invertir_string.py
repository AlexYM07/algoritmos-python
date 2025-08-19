def invertir_string(string):
    inversa = ""
    for i in string:
        inversa = i + inversa
    return inversa

print(invertir_string("hola"))