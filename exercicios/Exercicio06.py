print()
print()
print("*************************************")
print("|   Programa Desconto para 200      |")
print("|           Versão 1.0              |")
print("*************************************")
print()
print()

va = input("Qual o valor total da conta?")
v = float(va.replace(",","."))

if(v >= 200): 
    print(f"Que sorte em. Por seu valor ser maior que R$200 vai ter 10% de desconto")
    print(f"Agora o que você iria pagar {v} agora vai ser, {v * 0.9}")