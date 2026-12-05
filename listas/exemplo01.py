nome = "Nicolas"
nome = "Carlos"
# o 2º nome vai substituir o 1º

nome = ["Nicolas", "Brenda", "Cralos"]
# Lista de nomes

aleatorios = [1.34, 34, "Cleide"]
#               0    1     3
# Algumas listas pode ser feitas com varios valores distintos, exemplo de cima

# Criar lista
frutas = ["Maça", "Banana", "Abóbora", "Tomate"]

# Manda ele cru
print(frutas)

# Manda ele filtrado(Só os nomes)
print(*frutas)

# Manda ele filtrado e com algo na frente(no caso a ",")
print(*frutas, sep = ", ")

# Manda um em expecifico
print(f"A fruta do indice 2 é: {frutas[2]}")

# Adiciona um item ao fim da lista(Mas só se for depois dele)
frutas.append("Pera")
print(*frutas)

# Inclui um item em qualquer lugar da lista(Mas só se for depois dele)
# 1º epaço(O lugar que você quer colocar) - 2º espaço(O que você quer colocar)
frutas.insert(0, "Carambola")
print(*frutas)

# Excluir um item da lista
# Tem que usar o nome dele (somente o nome)
frutas.remove("Carambola")
print(*frutas)

# Excluir um item da lista
# Tem que usar o id dele (somente o id)
frutas.pop(0)
print(*frutas)

# Ele randomiza as frutas(Priorizando as letras maiusculas)
frutas.sort()
print(*frutas)

# Ele randomiza as frutas(agora ele está priorizando todas)
frutas.sort(key=str.lower)
print(*frutas)

# Quero inprimir a quantidade de itens da minha lista
print(len(frutas))

# Trabalgano com lista e laço
itens_compra = ["Árvore de natal",
                "Bolinhas",
                "pisca pisca"]

for item in itens_compra:
    print("Rodou")
