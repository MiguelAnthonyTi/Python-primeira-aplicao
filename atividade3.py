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