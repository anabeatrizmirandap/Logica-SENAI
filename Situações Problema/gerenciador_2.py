# Programa de Gerenciamento de Notas
import time
from colorama import Fore
notas = []
abaixo = 0
acima = 0

# Menu
print(Fore.LIGHTMAGENTA_EX + 'Bem vindos ao programa de gerenciação de notas')
opcao = ''
while opcao != '0':

    print('Escolha uma opção')
    print('')
    print(Fore.WHITE + '[1] - Cadastrar nota')
    print('[2] - Notas em ordem crescente')
    print('[3] - Ver quantidade de notas')
    print('[4] - Ver média das notas')
    print('[5] - Ver maior e menor nota')
    print('[0] - Sair')
    opcao = input('Digite a opção: ')
    try:
        if opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5' and opcao != '0':
            raise Exception
    except Exception:
        print('Erro, digite um número de 0 a 5')
    # Opção é 1
    if opcao == '1':
        while True:
            try:
                nota = float(input('Digite a nota: '))
                if nota < 0 or nota > 100:
                    raise Exception
                elif nota >= 0 or nota <100:
                    notas.append(nota)
                    break 
            except Exception:
                print('A nota deve ser entre 0 e 100')
            except ValueError:
                print('Digite apenas números')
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
            try:
                if escolha != '6' and escolha != '7' and escolha != '8' and escolha != '9':
                    raise Exception
            except Exception:
                print('O número deve ser entre 6 e 9')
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
            try:
                choosen = input('Digite a opção: ')
                if choosen != '10' and choosen != '11' and choosen != '12' and choosen != '13':
                    raise Exception
            except Exception:
                print('Escolha um número entre 10 e 13')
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