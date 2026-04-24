# Calculadora de despesa

opcao = 0
qtd = 0
despesas = 0
valor_total = 0

while opcao != "0":
    print("Escolha uma opção: ")
    print("[1] - Adicionar valor da despesa")
    print("[2] - Mostrar a quantidade de despesas e o valor total")
    print("[3] - Dividir com mais pessoas")
    print("[0] - Sair")
    opcao = input("Digite uma opção: ")
    if opcao == "1":
        valor = float(input("Adicione o valor da sua despesa: "))
        valor_total = valor_total + valor
        qtd = qtd + 1
        print(f"{valor} foi adicionado com sucesso ao seu valor total")
    elif opcao == "2":
        print(f" Sua despesa é de {qtd} e seu valor total é {valor_total}")
    elif opcao == "3":
        pessoas = int(input("Quantas pessoas você deseja dividir?: "))
        valor_dividido = valor_total / pessoas
        print(f" O valor que irá ser pago por cada pessoa será {valor_dividido}")
    