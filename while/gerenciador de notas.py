# Programa de Gerenciamento de Notas
import time
from colorama import Fore
notas = []
abaixo = 0
acima = 0

# Menu
opcao = ''
while opcao != '0':
    print(Fore.LIGHTMAGENTA_EX + 'Bem vindos ao programa de gerenciação de notas')
    print('Escolha uma opção')
    print('')
    print(Fore.WHITE + '[1] - Cadastrar nota')
    print('[2] - Notas em ordem crescente')
    print('[3] - Ver quantidade de notas')
# Fazer menu, para as acima da media ou abaixo
    print('[4] - Ver média das notas')
    print('[5] - Ver maior e menor nota')
    print('[0] - Sair')
    opcao = input('Digite a opção: ')
    # Opção é 1
    if opcao == '1':
        nota = float(input('Digite a nota: '))
        notas.append(nota)
    elif opcao == '2':
        notas.sort()
        print('As notas em ordem crescentes ficam:')
        for notinha in notas:
            print(notinha)
    elif opcao == '3':
        while True:
            print('Escolha uma opção: ')
            print('[6] - Notas abaixo da média')
            print('[7] - Notas acima da média')
            print('[8] - Total')
            print('[9] - Voltar')
            media = sum(notas)/len(notas)
            escolha = input('Digite a opção: ')
            if escolha == '6':
                media = sum(notas)/len(notas)
                for notinha in notas:
                    if notinha <= media:
                        abaixo += 1
                        print(f'Há {abaixo} nota(s) abaixo da média')
                    else:
                        acima += 1
            elif escolha == '7':
                print(f'Há {acima} nota(s) acima da média')
            elif escolha == '8':
                print(f'Há {len(notas)} nota(s) no total')
            elif escolha == '9':
                break
    elif opcao == '4':
        media = sum(notas)/len(notas)
        print(f'A média das notas é {media}')
    elif opcao == '5':
        while True:
            print('O que você deseja ver?')
            print('[10] - Maior nota')
            print('[11] - Menor nota')
            print('[12] - Ambas')
            print('[13] - Voltar')
            choosen = input('Digite a opção: ')
            if choosen == '10':
                print(f'A maior nota é {max(notas)}')
            elif choosen == '11':
                print(f'A menor nota é {min(notas)}')
            elif choosen == '12':
                print(f'A maior nota é {max(notas)} e a menor é {min(notas)}')
            elif choosen == '13':
                break
    elif opcao == '0':
        break