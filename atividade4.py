print('Atividade ➃ ')
print()


##  Crie um dicionário representando informações sobre uma pessoa, como nome, idade e cidade.

familias = [

    {'Nome': 'Miguel Anthony', 'Idade': '22 anos', 'Cidade': 'Itabirito(MG)'},
    {'Nome': 'Diego Nascimento', 'Idade': '22 anos', 'Cidade': 'Itabirito(MG)'}

]

cabecalho = (f'{'NOME'.ljust(20)} | {'IDADE'.ljust(20)} | {'CIDADE'}')
linha = '-' * (len(cabecalho))
print(cabecalho)
print (linha)

for familia in familias: 
    nome = familia ['Nome']
    idade = familia ['Idade']
    cidade = familia ['Cidade']

    print(f'{nome.ljust(20)} | {idade.ljust(20)} | {cidade}')
