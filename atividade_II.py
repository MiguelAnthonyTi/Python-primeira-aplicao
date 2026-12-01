#Exercicio 1; - Solicite ao usuário que insira um número e, em seguida, 
# use uma estrutura if else para determinar se o número é par ou ímpar.
import os 

def par_impar():
    numero = int (input('Digite um numero: '))

    if numero % 2 == 0 :
        print('O numero Escolhido é um numero PAR')
    else:
        os.system('cls')
        print('O numero Escolhido é IMPAR')

## 2 - Pergunte ao usuário sua idade e, com base nisso, use uma estrutura if elif else para classificar a idade em categorias de acordo com as seguintes condições:
## Criança: 0 a 12 anos;
## Adolescente: 13 a 18 anos;
## Adulto: acima de 18 anos.


def anos_de_idade():
    idade = int (input('\nQual é a sua Idade: '))

    if idade >= 0 and idade <= 12:
        print ('Criança')
    elif idade >= 13 and idade <= 18:
        print('Adolescente')
    else:
        os.system('cls')
        print('Adulto')


## 3- Solicite um nome de usuário e uma senha e use uma estrutura if else para verificar
## se o nome de usuário e a senha fornecidos correspondem aos valores esperados determinados por você.

def autentificacao():

    usuariodigitado = str (input('\nDigite seu nome de usuário:\n '))
    usuario = 'Neymar'

    if usuario != usuariodigitado:
        print('Usuário Incorreto!')
    else:
        print('Usuário Correto.\n')

    senhadigitada = int (input('Digite sua senha: '))
    senha = 1234

    if senha != senhadigitada:
        os.system('cls')
        print('Senha Incorreta')
    else:
        os.system('cls')
        print('Senha Correta')



## - Solicite ao usuário as coordenadas (x, y) de um ponto qualquer
## e utilize uma estrutura if elif else para determinar 
## Em qual quadrante do plano cartesiano o ponto se encontra de acordo com as seguintes condições:

def plano_cartesiano():
    print('\nPlano Cartesiano')

    eixo_x = float (input('Digite um numero (x):\n' ))
    eixo_y = float (input('Digite um numero (y):\n' ))

    if eixo_x > 0 and eixo_y > 0:
        print('O plano Cartesiano se Encontra no 1° Quadrante!')
    elif eixo_x < 0 and eixo_y > 0:
        print('O plano Cartesiano se Encontra no 2° Quadrante')
    elif eixo_x < 0 and eixo_y < 0:
        print('O plano Cartesiano se Encontra no 3° Quadrante')
    elif eixo_x > 0 and eixo_y < 0:
        print('O plano Cartesiano se Encontra no 4° Quadrante')
    else:
        ('O ponto esta localizado na Origem!')



def main():
    plano_cartesiano()

if __name__ == '__main__':
       main()





