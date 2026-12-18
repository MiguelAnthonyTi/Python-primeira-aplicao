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


print('\n Exercicio N° 2')

## 2 - Utilizando o dicionário criado no item 1:
## Modifique o valor de um dos itens no dicionário (por exemplo, atualize a idade da pessoa);
## Adicione um campo de profissão para essa pessoa;
## Remova um item do dicionário.


for familia in familias :
    if familia  ['Nome'] == 'Miguel Anthony':
        familia ['Idade'] = 23
        familia ['Profissao'] = 'DEV'
        del familia ['Cidade']

cabecalho = f"{'NOME'.ljust(15)} | {'IDADE'.ljust(8)} | {'CIDADE'.ljust(18)} | {'PROFISSÃO'}"
print(cabecalho)
print('-' * len(cabecalho))

for familia in familias:
    nome = familia.get('Nome', '-')
    idade = str(familia.get('Idade', '-'))
    cidade = familia.get('Cidade', 'Removida')
    profissao = familia.get('Profissao', 'Não Encontrada')
    
    print(f'{nome.ljust(15)} | {idade.ljust(8)} | {cidade.ljust(18)} | {profissao}')


print('\nExercicio N° 3:')

# Crie um dicionário que relacione os números de 1 a 5 aos seus respectivos quadrados.
numeros_quadrados = {x: x**2 for x in range(1, 6)}
print(numeros_quadrados)


potencias = {
    'Primeiro_numero': 1,
    'Segundo_numero': 4,
    'Terceiro_numero': 9,
    'Quarto_numero': 16,
    'Quinto_numero': 25
}

cabecalho = f"{'Primeiro_numero'.ljust(22)} | {'Segundo_numero'.ljust(22)} | {'Terceiro_numero'.ljust(22)} | {'Quarto_numero'.ljust(22)} | {'Quinto_numero'}"

print('-' * len(cabecalho))
print(cabecalho)
print('-' * len(cabecalho))

# Buscando os valores diretamente no dicionário e convertendo para str()
primeiro = str(potencias['Primeiro_numero'])
segundo  = str(potencias['Segundo_numero'])
terceiro = str(potencias['Terceiro_numero'])
quarto   = str(potencias['Quarto_numero'])
quinto   = str(potencias['Quinto_numero'])

print(f'{primeiro.ljust(22)} | {segundo.ljust(22)} | {terceiro.ljust(22)} | {quarto.ljust(22)} | {quinto}')