import time

lista = []

# Menu

while True:
    print("Seja bem vindo")
    time.sleep(0.1)
    print()
    print("[1] - Adicionar")
    print("[2] - Listar")
    print("[3] - Quantidade total")
    print("[0] - Sair")
    print()
    time.sleep(0.1)
    opcao = input("Digite uma opção: ")
    time.sleep(0.1)
    if opcao == "1":
        #Adicionar novas roupas
        print("Bem vindo coloque abaixo as informações")
        print()
        time.sleep(0.5)
        maquiagem = {}
        maquiagem["produto"] = input("Digite o produto: ")
        print()
        maquiagem["cor"] = input("Digite a cor:")
        print()
        maquiagem["tipo"] = input("Digite o tipo:")
        print()
        maquiagem["valor"] = input("Digite o valor: ")
        print()
        lista.append(maquiagem)
   
    if opcao == "2":
        # Listar tudo
        print("lista por inteiro")
        time.sleep(0.5)
        print()
        print("Lista")
        print()
        for item in lista:
            for chave, valor in maquiagem.items():
                print(f"{chave}: {valor}")
                print()
       
    if opcao == "3":
        # Quantidade total
        print("Tamanho")
        time.sleep(0.5)
        print(f"{len(lista)}")
        print()
        time.sleep(2)
       
    if opcao == "0":
        break