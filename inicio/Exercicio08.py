print()
print()
print("************************************")
print("|   Programa Reajuste de salário   |")
print("|           Versão 1.1             |")
print("************************************")
print()
print()
nome = input("Qual o seu nome: ")
cargo = input("Qual o seu cargo: ")
sa = input("Qual o seu salario: ")
salario = float(sa.replace(",","."))

if salario < 1000:
    print(f"Senhor {nome}, de cargo {cargo}, por seu salário ser abaixo de 1000 você tera um aumento de 10%, no caso, seu salário agora é {salario*1.10}")
else:
    print(f"Senhor {nome}, de cargo {cargo}, por seu salário ser acima de 1000 você mantera o seu salário sem alterações, seu salário, continua sendo, {sa}")