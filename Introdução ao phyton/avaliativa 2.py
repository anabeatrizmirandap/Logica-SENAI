produto = str(input('Digite o nome do produto : '))

preco = float(input('Digite o preço do produto : '))

divisao = preco / 100

porcentagem =  divisao * 5

resultado = preco + porcentagem

print(f' o novo preço do produto é {resultado}, ele teve aumento de {porcentagem} reais ')