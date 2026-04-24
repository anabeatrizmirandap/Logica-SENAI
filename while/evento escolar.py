from time import sleep
participantes = []

sleep(0.5)
print('Inscrição para o evento escolar:')
print()
sleep(0.5)

while True :
    sleep(0.5)
    print('MENU')
    sleep(0.5)
    print('[1] Cadastrar participantes')
    sleep(0.5)
    print('[2] Exibir o total de inscritos')
    sleep(0.5)
    print('[3] Exibir a lista em ordem alfabética')
    sleep(0.5)
    print('[4] Consultar nome')
    sleep(0.5)
    print('[5] Sair')
    sleep(0.5)
    print()
    opcao = input('Digite a opção: ')
    sleep(0.5)
    print()
   
# Cadastro de participantes:
    if opcao == '1':
        sleep(0.5)
        print('Cadastro de participantes!')
        sleep(0.5)
        print('[2] Para sair')
        sleep(0.5)
        print()
        while True:
            participante = input('Digite o nome do participante: ')
            sleep(0.5)
            if participante in participantes:
                print('Esse participante já está na lista')
                sleep(0.5)
            else:
                participantes.append(participante)
                print('Participante adicionado!')
                sleep(0.5)
            if participante == '2':
                participantes.remove('2')
                print()
                break
# Total de inscritos:
    if opcao == '2':
        sleep(0.5)
        print('Quantidade de participantes presentes na lista:')
        sleep(0.5)
        print(f'Há {len(participantes)} participantes na lista.')
        sleep(0.5)
        print('')
# Lista em ordem alfabética
    if opcao == '3':
        sleep(0.5)
        print('Participantes presentes na lista:')
        sleep(0.5)
        participantes.sort()
        for participante in participantes:
            print(participante)
            print('')
            sleep(0.5)
# Consulta de nome:
    if opcao == '4':
        sleep(0.5)
        print('Consulta de nome:')
        sleep(0.5)
        nome = input('Digite o nome que deseja verificar: ')
        sleep(0.5)
        if nome in participantes:
            print('Pessoa encontrada. Deseja remove-la?')
            sleep(0.5)
            print('[S] Sim')
            sleep(0.5)
            print('[N] Não')
            sleep(0.5)
            escolha = input('Digite se deseja ou não: ')
            sleep(0.5)
            if escolha == 'S':
                participantes.remove(nome)
                print('Participante removido')
                sleep(0.5)
            elif escolha == 'N':
                print('Ok!')
                sleep(0.5)
        else:
            print('Pessoa não encontrada. Deseja adiciona-la?')
            sleep(0.5)
            print('[S] Sim')
            sleep(0.5)
            print('[N] Não')
            sleep(0.5)
            decisao = input('Digite se deseja ou não: ')
            sleep(0.5)
            if decisao == 'S':
                participantes.append(nome)
                print('Participante adicionado')
                sleep(0.5)
            elif escolha == 'N':
                print('Ok!')
                sleep(0.5)
# Sair
    if opcao == '5':
        break