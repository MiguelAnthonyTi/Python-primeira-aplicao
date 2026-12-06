import os

## Crie uma lista para cada informação a seguir:
# - Lista de numeros 1 a 10
# - Lista com Quatro nomes
# - Lista com o ano que você nasceu e o nao atual 

def separando_atividades():
    print('-------------------------------------------------------------------------------------------------')



print (' Atividade 1:')

decimal = [1,2,3,4,5,6,7,8,9,10,]

nomes = ['Miguel,Leugim,Anna,Jesus',]

data = ['16/10/2003', '05/12/2026',]

print(f'\nLista de 1 a 9: {decimal}')
print(f'\nLista de Nomes: {nomes}')
print(f'\nLista de data atual e a de nascimento: {data}')

separando_atividades()

# Crie uma lista e utilize um loop for para pecorrer todos os elementos da lista
print('\nAtividade 2:')

livros_lidos = ['Mais esperto que o Diabo','O pode do Habito','Hobbit']

for livro in livros_lidos:
    print(f'- {livro}')

separando_atividades()
#Utilize o loop for para caucular a soma dos numeros impares de 1 a 0 
print()
print('Atividade 3:')

soma = 0
# Estou usando o Range para eu mesmo definir o tamamnho que o for vai pecorrer
# Quando usamos apenas usamos um numero no range ele sempre vai ser a parada , nesse caso a parada é o 11
# então irá parar no 10 por que o indice começa em 0 
for numero in range (11): 
    if numero % 2 != 0:
        soma += numero
print(f'A soma dos impares é de: {soma}')

separando_atividades()

print()
print('Atividade 4')

for numero in range (10,0,-1):
    print(f'- [{numero}]')

separando_atividades()


print('\n Atividade 5')
# Solicite o usuário um numero e em seguida utilize um loop for para imprimir a tabuada desse numero indo de 1 a 10

numeros = int(input('Digite um numero: '))

for i in range(1,11):
    print (f'{numeros} X {i} = {numeros*i}')

separando_atividades()

print('\n Atividade 6')

lista_de_numeros = [1,"abc",4,5,6,7,9,]
soma = 0

for numero in lista_de_numeros:
    try:
        soma += int (numero)
    except ValueError:
        print(f'Ignorando o Valor invalido {numero}')
print(f'O valor total é: {soma}')

separando_atividades()

print('\n Atividade 7:')
# Construa um codigo que calcule a media dos valroes em uma lista. Utilize um bloco try-except para lidar com a divisão por zero, caso a lista esteja vazia.

lista_de_valores = [15,20,25,30]
soma_valores = 0

try:
    for valor in lista_de_valores:
        soma_valores += valor
    media = soma_valores / len(lista_de_valores) # o LEN serve para saber quantos elementosd temos na lista!
    print(f'Media dos Valores: {media}')
except ZeroDivisionError:
    print(' A lista está Vazia, não é possivel caucular a media.')
except Exception as e: ## Qual foi a desse (e)? --> Pega todos os erros do python e vê qual vai acontecer, então é uma variavel com todos erros
#O erro que acontecer ele vai pegar por causa desse [as e] ai e vai colocar na tela.
    print(f'Ocorreu um erro {e}')