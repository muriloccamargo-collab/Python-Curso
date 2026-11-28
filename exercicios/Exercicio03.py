print()
print()
print("************************************")
print("|       Programa inpar ou par      |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

nu = input("Escolha um número inteiro ")
n = float(nu.replace(",","."))

if (n % 2) == 1:
    print("Seu número é impar")
    exit()
if (n % 2) == 0:
    print("Seu número é par")
    exit()
else:
    print("Para com a resenha lenda, não vale 0")