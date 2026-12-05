dicionario = {"nome": "Carlos", "preco": 1500, "estoque": 67}

dicionario["preco"] *= 1.1
dicionario["categoria"] = "Pessoa"

print(round(dicionario["preco"], 2))
for chave, valor in dicionario.items():
    print(chave, "->" , valor)