print()
print()
print("************************************")
print("|      Programa de Tabuada         |")
print("|           Versão 1.1             |")
print("************************************")
print()
print()

nu = int(input("Ecolha a tabuada de um número: "))
soma = 0

for x in range(1, 11):
    soma = x * nu
    print(f"{nu} X {x} = {soma}")