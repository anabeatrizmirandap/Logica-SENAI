def solicitar_numero():
    while True:
           try:
               print("")
               # numero que quero repetir
               seu_numero = float(input("Digite um numero de 0 a 5: "))
               # regras
               if seu_numero > 5 or seu_numero < 0:
                   # quando acertar para o while
                   return seu_numero
               else:
                   raise Exception
                   break
           except Exception:
                print("Insira um número válido(um numero de 0 a 5). Ex: 3")

import random
print("Bem vinos ao jogo do par ou ímpar!")
opcao = ""
numeros = []
while opcao != "0":
    print("Selecione uma opção.")
    print("[0] Sair")
    print("[1] Digitar número")
    opcao = input("Informe a opção escolhida:")
    par_impar = input("Realize sua escolha , par ou ímpar:")
    num_aleatorio = random.randint(0, 5)
    if opcao == "1":
        while True:
           try:
               print("")
               seu_numero = float(input("Digite um número de 0 a 5: "))
             
               if seu_numero > 5 or seu_numero < 0:
                   raise Exception
               else:
                   break
           except Exception:
                print("Insira um número válido(um número de 0 a 5). Ex: 3")
   
    resultado = seu_numero + num_aleatorio          
    print(f"A soma é igual á {resultado} ")
    if resultado == 1:
         print("Ímpar")
    elif  resultado == 3:
         print("Ímpar")
    elif  resultado == 5:
         print("Ímpar")
    elif  resultado == 7:
         print("Ímpar")
    elif  resultado == 9:
         print("Ímpar")
    else:
         print("Jogador que escolheu par ganhou!")
    if resultado == 2:
         print("Par")
    elif  resultado == 4:
         print("Par")
    elif  resultado == 6:
         print("Par")
    elif  resultado == 8:
         print("Par")
    elif  resultado == 10:
         print("Par")
    else:
         print("Jogador que escolheu ímpar ganhou!")