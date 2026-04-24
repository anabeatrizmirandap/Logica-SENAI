distancia_total = 800
distancia_percorrida = 90
distancia_restante = distancia_total - distancia_percorrida

km_por_litro = 7
litros_restantes = 10
km_restantes = km_por_litro * litros_restantes

distancia_falta = distancia_restante - km_restantes
litros_falta = distancia_falta / km_por_litro

preco_litro = 6.9
preco_total = litros_falta * preco_litro

print(f'É preciso {litros_falta} litros para essa viagem e {preco_total} reais')

