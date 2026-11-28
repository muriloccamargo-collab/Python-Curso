print()
print()
print("************************************")
print("|        Programa Reajuste         |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

salario = input("Qaul o seu salário? ")
sa = float(salario.replace(",","."))


if sa >= 500:
    print("Você não tera aumento, seu lixo")
else: 
    print(f"Você vai ter um aumento de 30% no salário, seu pobre, agora é {(sa*1.30):.2f}")