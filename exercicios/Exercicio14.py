import time
import os
  
print()
print()
print("************************************")
print("|     Programa calculadora         |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

print("1) +")
print("2) -")
print("3) *")
print("4) /")
op = int(input("Qual operação você deseja fazer"))
nu1 = input("Qual o primeiro número: ")
n1 = float(nu1.replace(",","."))
nu2 = input("Qual o segundo número: ")
n2 = float(nu2.replace(",","."))
if(op == 1):
    r = n1 + n2
    print(f"O resultado é{r}: ")
if(op == 2):
    r = n1 - n2
    print(f"O resultado é{r}: ")
if(op == 3):
    r = n1 * n2
    print(f"O resultado é{r}: ")
if(op == 4):
    if(n1 or n2 == 0):
        print(f"Não pode isso não mané")
        exit()
    r = n1 / n2
    print(f"O resultado é{r}: ")


time.sleep(2)
def limpar_terminal():
  os.system("cls" if os.name == "nt" else "clear")
limpar_terminal()