#criar um dicionario
#cave / valor
#chave sempre entre aspas e minusculo

aluno = {
    "nome":"Ana Beatriz",
    "idade":16,
    "série":2,
    "altura":1.75
    }

#Adicionar um campo/característica
aluno['genero'] = 'Feminino'
aluno['cidade'] = 'Guararapes'


#Exibir um dicionariro
for chave, valor in aluno.items():
    print(f'{chave}: {valor}')

print(aluno['nome'])
