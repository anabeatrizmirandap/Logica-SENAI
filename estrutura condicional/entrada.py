nascimento = int(input('Digite seu ano de nascimento:'))
estudante = input('É estudante?:')
idade = 2026 - nascimento
if estudante == 'sim' or idade >= 60:
    print('paga meia entrada')
else:
    print('paga inteira')
    