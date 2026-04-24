# Jogo par ou ímpar
import random
num_aleatorio = random.randint(0, 5)

while True:
    print('Jogo Par ou Ímpar!')
    print()
    print('Escolha par ou impar para logo saber se você vai ganhar ou perder o jogo!')
    print('Digite [1] para jogar')
    print('Digite [2] para sair')
    jogo = input('Vamos jogar?: ')
    print()
    if jogo == '1':
        print('Escolha:')
        print('Digite [3] para par')
        print('Digite [4] para impar')
        escolha = input('Digite sua escolha: ')
        seu_num = int(input('Digite um número de 1 a 5: '))
        soma = num_aleatorio % seu_num
        if soma == 0 and escolha == '3':
            print(f'Parabéns! Você ganhou!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma >= 0 and escolha == '3':
            print(f'Você perdeu!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma == 0 and escolha == '4':
            print(f'Você ganhou!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma >= 0 and escolha == '4':
            print(f'Você ganhou!O número escolhido pela máquina era {num_aleatorio}')
            print()
    elif jogo == '2':
        break


