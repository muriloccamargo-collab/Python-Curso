print()
print()
print("**************************************")
print("|      Programa Maior de Idade       |")
print("|            Versão 1.0              |")
print("**************************************")
print()
print()

idade = int(input("Qual a sua idade"))

if(idade >= 100 ):
    print("Pode para de se fingir de vivo tá bom?")
    exit()
if(idade < 0 ):
    print("Como você tá digitando isso?")
    exit()
if(idade >= 18 ):
    print("Você é maior de idade")
    exit()
if(idade < 18 ):
    print("Você não é de maiore")
    exit()
