def palindromo(num):
    num = str(abs(num))
    return num == num[::-1]

print(palindromo(121))