import time

print()
print()
print("************************************")
print("| Programa Impreção de números par |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

n = input("Escolha um número, eu gosto de pares!! ")
numero = float(n.replace(",","."))
resto = numero % 2

if resto == 0:
    print(f"{n}")
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print("Gosto desse número :)")
    
if resto == 1:
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print("Que porra é essa ):(")