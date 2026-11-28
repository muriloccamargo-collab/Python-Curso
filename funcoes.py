def saudacao():
    print("Carlos")


def imprimirNome(nome, sobrenome):
    print(f"Nome informado: {nome}")
    print(f"Sobrenome informado: {sobrenome}")
    print(f"Nome Completo: {nome} {sobrenome}")


def dobro(n):
    return f"Seu numero, que é {n}, dobrado é {n*2}"


# Função com retorno
def devolveLivro(livro):
    return f"Devolução: {livro}"


saudacao()
imprimirNome("Carlos", "Almeida")

dobra = dobro(2)
print(dobra)

print(devolveLivro("Adalverto life"))

