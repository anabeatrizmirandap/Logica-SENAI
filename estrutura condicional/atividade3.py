ano_de_nascimento = int(input('Digite o ano de nascimento:'))
ano_atual = int(input('Digite o ano atual:'))
idade = ano_atual - ano_de_nascimento
if idade >= 18:
    print('é de maior')
else:
    print('é de menor')
    
