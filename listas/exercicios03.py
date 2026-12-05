numeros = [3, 8, 1, 9, 4, 7]
nm = []

for n in range(6):
    if(numeros[n] > 5):
        nm.append(numeros[n])
print(*nm, sep=", ")