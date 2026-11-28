import time


#solicite a temperatura para o usuário. Se estier abaixo de 16ºC, informe ao usuario para pegar uma blusa
print("Vou te responder se presisa de uma blusa ou não")
Temperatura = int(input("Qual a temperatura atual, em ºC: "))
if 0 < Temperatura <= 16:
    print("Vai pegar uma blusa lenda")
    exit()

if 30 > Temperatura  >= 17:
    print("Pega um oculos de sol")
    print("Ainda tá muito calor para pegar uma blusa")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(2)
    print("Friaquento do cão")
    exit()
else:
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(2)
    print("Você ainda me pergunta?")
    exit()
