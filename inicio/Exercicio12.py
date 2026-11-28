import time

print()
print()
print("************************************")
print("| Programa de número para ou ímpar |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

n = input("Escolha um número ")
numero = float(n.replace(",","."))
r = numero % 2

if r  == 1:
    print("O número é impar")
    exit()
if r  == 0:
    print("O número é par")
    exit()
else:
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print("Que")