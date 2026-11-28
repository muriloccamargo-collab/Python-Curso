print()
print()
print("************************************")
print("|        Programa Reajuste         |")
print("|           Versão 1.0             |")
print("************************************")
print()
print()

precoCompra = float(input("Digite o preço de compra do produto: "))
percentualAplicado = float(input("Digite o percentual a ser aplicado: "))

precoVenda = precoCompra + (precoCompra * percentualAplicado / 100)

print(f"Preço de Venda: R${precoVenda}")

if percentualAplicado < 50:
    print("Percentual inferior a 50 - o produto será vendido com marem pequena de lucro")