# Programa que pede nome e número, e imprime saudação se número > 2
nome = input("Digite seu nome: ")
numero = int(input("Digite um número: "))

if numero > 2:
    x = 0
    while (x < numero):
        print(f"Olá {nome}")
        x += 1
else:
    print("Número não é maior que 2.")  # Mensagem opcional para o caso contrário
