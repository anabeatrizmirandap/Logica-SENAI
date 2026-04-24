# para importar funções externas precisamos usar
# from arquivo import nome_das_funcoes
from funcoes import calcular_idade_try

idade = calcular_idade_try()
sexo = input('Digite seu sexo masculino ou feminino:')

if sexo == 'feminino' and idade >= 62:
    print('pode se aposentar')
elif sexo == 'masculino' and idade >= 65:
    print('pode se aposentar')
else:
    print('não pode se aposentar')
