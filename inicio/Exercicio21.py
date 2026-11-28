soma = 0

print()
print()
print("************************************")
print("|   Programa escolha 15 números    |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

for i in range(1, 16):
  numero = int(input(f"Digite o {i}º número inteiro: "))
  soma += numero

print(f"\nA somatória dos 15 números é: {soma}")
