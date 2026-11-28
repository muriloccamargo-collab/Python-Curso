print()
print()
print("**********************")
print("|  Programa de Menu  |")
print("|     Versão 1.0     |")
print("**********************")
print()
print()

# criar um mrnu de opções
    # Escolha uma opção
        # 1)Soma Total
        # 2)Tabuada
        
print("Escolha uma opção: ")
# Esse \t faz ter tipo um tap
print("\t 1) Soma Total")
print("\t 2) Tabuada")
opcao = int(input("Opção: "))
if opcao == 1:
    soma = 0
    for i in range(1, 16):
        numero = int(input(f"Digite o {i}º número inteiro: "))
        soma += numero

    print(f"\nA somatória dos 15 números é: {soma}")
if opcao == 2:
    nu = int(input("Ecolha a tabuada de um número: "))
    soma = 0

    for x in range(1, 11):
        soma = x * nu
        print(f"{nu} X {x} = {soma}")
else:
    print("Para com isso seu comédia")