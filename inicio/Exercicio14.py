import time
import os
  
print()
print()
print("************************************")
print("|     Programa X1 de números       |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

print("Hoje teremos um combate entre números!!")
time.sleep(1)
nu1 = input("De um lado nós temos: ")
n1 = float(nu1.replace(",","."))
nu2 = input("E do outro temos: ")
n2 = float(nu2.replace(",","."))

def limpar_terminal():
  os.system("cls" if os.name == "nt" else "clear")

if n1 > n2:
    print(f"Nesse X1 lendario o {n1} foi vitorioso!!!!")
elif n1 < n2:
    print(f"E nessa luta épica o {n2} foi o campeão!!!!")
else: 
    print("Porque inpatou?")
    time.sleep(2)
    print("Que chato :|")
time.sleep(5)
limpar_terminal()