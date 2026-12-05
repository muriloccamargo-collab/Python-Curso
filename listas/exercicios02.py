numeros = []
soma = 0

for i in range(4):
    nu = input(f"Digite {i + 1}º número: ")
    n = float(nu.replace(",","."))
    numeros.append(n)
    soma = soma + n

print("A lista: ", numeros)
# Esse sum ele noma os números que tem no array
print("Soma:", sum(numeros))
