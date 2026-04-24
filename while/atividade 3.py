# Programa
import math
opcao = 0


while opcao != "0":
        print("Coloque uma opção: ")
        print("[1] - Raiz quadrada")
        print("[2] - Quadrado")
        print("[3] - Cubo")
        print("[4] - Tabuada")
        print("[0] - Sair")
        opcao = input("Coloque uma opção: ")
        if opcao == '1':
            numero = float(input("Escreva um número: "))
            raiz = math.sqrt(numero)
            print(f"A raiz quadrada do número {numero} é: {raiz}")
        elif opcao == "2":
            numero = float(input("Escreva um número: "))
            quadrado = numero * numero
            print(f"O número {numero} ao quadrado é {quadrado}")
        elif opcao == "3":
            numero = float(input("Escreva um número: "))
            cubo = numero * numero * numero
            print(f"O Número {numero} ao cubo é {cubo}")
        elif opcao == "4":
            numero = float(input("Digite um número: "))
            por1 = numero * 1
            por2 = numero * 2
            por3 = numero * 3
            por4 = numero * 4
            por5 = numero * 5
            por6 = numero * 6
            por7 = numero * 7
            por8 = numero * 8
            por9 = numero * 9
            por10 = numero * 10
            print(f"A tabuada do {numero} é")
            print(f"O {numero} vezes o 1 é {por1}")
            print(f"O {numero} vezes o 2 é {por2}")
            print(f"O {numero} vezes o 3 é {por3}")
            print(f"O {numero} vezes o 4 é {por4}")
            print(f"O {numero} vezes o 5 é {por5}")
            print(f"O {numero} vezes o 6 é {por6}")
            print(f"O {numero} vezes o 7 é {por7}")
            print(f"O {numero} vezes o 8 é {por8}")
            print(f"O {numero} vezes o 9 é {por9}")
            print(f"O {numero} vezes o 10 é {por10}")
