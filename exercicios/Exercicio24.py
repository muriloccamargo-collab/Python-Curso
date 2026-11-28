import time
import os

print()
print()
print("************************************")
print("|  Programa de Tabuada do 1 ao 10  |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

def limpar_terminal():
  os.system("cls" if os.name == "nt" else "clear")

for tabuada in range(1, 11):
    print(f"Tabuada do {tabuada}")
    for numero in range(1, 11):
        soma = tabuada * numero
        print(f"{tabuada} X {numero} = {soma}")
    time.sleep(2)
    print()
    print()
limpar_terminal()
    