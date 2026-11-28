print()
print()
print("************************************")
print("|  Programa Temperatura > que 30   |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

temp = input("Qual a temperatura atual? ")
t = float(temp.replace(",","."))

if( t > 30):
    print(f"Tá no RJ para tá com esse calor de {t}")
if( t < 0 ):
    print("Coloca uma blisa aí o lenda")
if( t < 30):
    print(f"Tá sussa {t}")