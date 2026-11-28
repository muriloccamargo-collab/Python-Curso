import time

print()
print()
print("************************************")
print("| Programa Classificação de idade  |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

idade = int(input("Escolha um número "))

if( idade < 11):
    print("Crianção")
if( idade < 17):
    print("Aborrecente")
if( idade < 59):
    print("Adulto, apenas")
if( idade > 100):
    print("Entidade cósmica")
if( idade > 60):
    print("Idoso")
