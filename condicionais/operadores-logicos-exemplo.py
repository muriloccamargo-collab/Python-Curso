# Operadores lógico
# and - É o e, os dois tem que ser verdadeiro para funcionar
# or - É o ou, um deles tem que ser verdadeiro para funcionar
# not - É a !, ela inverte a "polaridade" do True e do False

idade = int(input("Qual a sua idade? "))
ingresso = input("Você tem o ingresso? S/N ")

if idade >= 18 and ingresso == "S" or ingresso == "s":
    print("Seja bem vindo a festa")
    exit()
else:
    print("SAIA DA MINHA FRENTE SEU BUXA")