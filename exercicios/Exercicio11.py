print()
print()
print("**************************************")
print("|      Programa Calculo do Média     |")
print("|            Versão 1.0              |")
print("**************************************")
print()
print()

me = input("Qual foi a sua média? ")
m = float(me.replace(",","."))

if (m == 10):
    print("Flawless Victory")
if (m >= 7):
    print("Boa você passou de ano")
if (m < 0): 
    print("Como você conseguil fazer isso?")
if (m > 7):
    print("Betinha, não passou nem de ano kkkkkkkkk")