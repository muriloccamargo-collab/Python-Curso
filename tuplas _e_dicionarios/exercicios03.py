agenda = {
    "Ana": "(11) 98765-4321",
    "Bruno": "(11) 91234-5678",
    "Carla": "(11) 99887-6655"
}

nome_busca = input("Digite o nome do contato: ")

resultado = agenda.get(nome_busca, "Contato não encontrado")

print(resultado)
