#Mensagem automática
from datetime import  datetime


def mensagem_automatica(nome):
    if datetime.now().hour <= 5:
        print(f'Boa madrugada, {nome}')
    elif datetime.now().hour > 5 and datetime.now().hour <12:
        print(f'Bom dia, {nome}')
    elif datetime.now().hour >12 and datetime.now().hour <19:
        print(f'Boa tarde, {nome}')
    elif datetime.now().hour >19 and datetime.now().hour <=24:
        print(f'Boa noite, {nome}')
        
        
nome = input('Qual o seu nome?')

mensagem_automatica(nome)
     
 