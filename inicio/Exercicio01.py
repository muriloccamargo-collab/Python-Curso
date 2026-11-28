print()
print()
print("*************************************")
print("| Programa idade de mês até minutos |")
print("|           Versão 1.0              |")
print("*************************************")
print()
print()

idade = int(input("Qual a sua idade, em anos? "))
meses = idade * 12
dias = idade * 365
horas = dias * 24
minutos = horas * 60

print("Sua idade em:")
print(f"Meses: {meses}")
print(f"Dias: {dias}")
print(f"Horas: {horas}")
print(f"Minutos: {minutos}")