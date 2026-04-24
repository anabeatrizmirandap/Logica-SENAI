from datetime import datetime

def calcular_idade_try():
    nascimento = int(input('Digite o seu ano de nascimento:'))
    idade = 2026 - nascimento
    return idade

def calcular_idade_try():
    while True:
        try:
            ano_atual = datetime.now().year
            nascimento = int(input('Digite o seu ano de nascimento:'))
            if nascimento > ano_atual:
                raise Exception
            else :
                idade = ano_atual - nascimento
                return idade
        except ValueError:
             print('Digite apenas números. Ex: 1980')
        except Exception:
            print('Digite um ano menor que o ano atual')
            
