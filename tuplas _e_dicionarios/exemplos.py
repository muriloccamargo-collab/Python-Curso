lista = [643, 84.0, "shfshd"]

# É uma dupla constante(Que não mudam, tipo quantos mêses tem)
tuplas = ()
data_nacimento = (5, 5, 2010)
print(data_nacimento)

# desempacotar a  tupla
dia, mes, ano = data_nacimento
print(f"O  Pietro nasceu em: {dia}/{mes}/{ano}")

# -------------------------- DICIONARIO --------------------------
nomes = ["Brenda", "Thiago", "Kelvyn"]
aluno = {"nome": "Brenda", "idade": 25, "nota": 10}# chave: valor
# o get serve para consultar alguma informação
print(aluno.get("idade"))
print(aluno.items())
for chave, valor in aluno.items():
    print(chave, "->" , valor)

# Estamos colocando mais valores dentro do lista(Isso é uma lista com dicionarios dentro)
alunos =[
    {"nome": "Brenda", "idade": 25, "nota": 10},# chave: valor
    {"nome": "Carlos", "idade": 20, "nota": 7.5},# chave: valor
    {"nome": "Cleide", "idade": 30, "nota": 11},# chave: valor
]

for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"]    )
