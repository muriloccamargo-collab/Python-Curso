print()
print()
print("**************************************")
print("|        Programa Trângulo           |")
print("|            Versão 1.0              |")
print("**************************************")
print()
print()

soma = 0

for x in range(1, 4):
    nu = input(f"Qual o {x}º lado do triângulo? ")
    n = float(nu.replace(",","."))
    if(n > 0):
        soma += n
    
print(f"O valor do triângulo é: ")
    