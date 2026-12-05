import random

receitas = {
    "Macarronada": ["Macarrão", "Molho de tomate", "Queijo"],
    "Arroz": ["Arroz", "Aguá", "Tempero"],
    "Tapioca": ["Nutella"],
    "Salgado": ["Frango", "Calabresa", "Presunto"]
}

def salvar(cardapio):
    # O cara força a criação/sobre escrita do arqui(Que foda)
    with open("semana.txt", "w", encoding="utf-8") as arquivo: 
        arquivo.write("Cardapio da Semana\n")
        for prato in cardapio:
            arquivo.write(f"Prato: {prato}\n")

def sortear_cardapio(dias):
    # O list ele pega somente as chaves das receitas
    return random.sample(list(receitas), dias)

try:
    dias_inseridos_pelo_usuario = int(input("Quantos dias vamos planejar? "))
    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)
    salvar(cardapio)
except ValueError:
    print("Como você conseguil fazer erro nisso?")