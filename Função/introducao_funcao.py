# Como criar uma função
# Estrutura
# def nome():

def exibir_saudacao():
    print('Bom dia')
    
def solicitar_nome():
    nome = input('Digite seu nome:')
    return nome

#Vamos usar o return quando precisar ultilizar aquela inforação
def somar():
    num1 = float(input('Digite um número:'))
    num2 = float(input('Digite outro número:'))
    resultado = num1 + num2
    return resultado
    
#Não preciso usar o return quando preciso só informar
def exibir_soma():
    num1 = float(input('Digite um número:'))
    num2 = float(input('Digite outro número:'))
    resultado = num1 + num2
    print(f'O resultado da soma é {resultado}')

#Usamos parametros para informar valores externos
#Usamos a vírgula para separar os parametros
def somar(num1, num2):
    resultado = num1 + num2
    return resultado



print(somar(5, 8))


#exibir_saudacao()

#print(solicitar_nome())

#print(somar())
    
exibir_soma()



    




