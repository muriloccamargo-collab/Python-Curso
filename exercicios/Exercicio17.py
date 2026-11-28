import time

print()
print()
print("**************************************")
print("|      Programa Permição festa       |")
print("|            Versão 1.0              |")
print("**************************************")
print()
print()

idade = int(input("Qual a sua idade? "))

if idade < 18:
    print("ok...")
    time.sleep(2)
    if(idade < 0):
        print("Com tú tá aqui meno?")
    elif(idade > 0):
        autorizacao = input("Pelomenos tem autorização tampinha?   s/n  ")
        if(autorizacao == "s"):
            print("ok, pode entrar tampinha")
        elif(autorizacao == "n"):
            print("GET OUT")
elif(idade > 100):
    print("Entre logo entidade")
elif(idade >= 18):
    print("Pode entrar mano")
    