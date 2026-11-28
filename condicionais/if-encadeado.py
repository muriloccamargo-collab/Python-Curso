print()
print()
print("************************************")
print("|       Programa viagem            |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

print("Menu")
print("\t1) Seu carro")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Bicicleta")
print("\t5) A pé")
opcao = int(input("Opção: "))
print(f"Você escolheu a opção {opcao}")

if(opcao == 1):
    print("Opção: Carro proprio")
    print("Vai gatar gasolina tua fi, boa sorte")
    exit()
elif(opcao == 2):
    print("Opção: Uber")
    print("Vai gatar muito dinheiro até lá fi, boa sorte")
    exit()
elif(opcao == 3):
    print("Opção: Carona")
    print("Teu amigo vai e chingar muito em.")
    exit()
elif(opcao == 4):
    print("Opção: Bicicleta")
    print("Tua perna vai doer depois em, mas boa opção :)")
    exit()
elif(opcao == 5):
    print("Opção: A pé")
    print("Aproveite a caminhada, epero que seja legal :)")
    exit()
else:
    print("Para de piada o lenda")