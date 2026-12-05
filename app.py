import os 

restaurantes  = ['Hamburguer','Pizza']

def nome_do_programa():
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
\n''')


def exibir_opcoes():

    print('1. Cadastrar Restaurante')
    print('2. Listar Restaurante')
    print('3. Ativar Restaurante')
    print('4. Sair')



def escolher_opcoes():
    try:

        valor_escolhido = int (input ('\nEscolha uma opção: '))
        print(f'\nVocê escolheu a opção: {valor_escolhido}')

        ### Se não indicarmos que a variavel valor escolhida não é int, sempre pegar os elses da condições.

        if (valor_escolhido == 1 ):
            cadastrar_restaurante()

        elif (valor_escolhido == 2):
            listar_restaurantes()

        elif(valor_escolhido == 3):
            print('Ativar Restaurante')

        elif(valor_escolhido == 4):
            finalizar_app()
        
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def finalizar_app ():
    substituindo_subtitulo('Encerrando Programa')

def opcao_invalida():
    substituindo_subtitulo ('Valor invalido')
    limpando_terminal()

def cadastrar_restaurante():
    substituindo_subtitulo('Cadastro de novos restaurantes\n')
    nome_restaurante = (input('Digite o nome do Restaurante que deseja cadastrar: '))

    # Essa linha abaixo, a palavra append funciona para adicionar a lista. 

    restaurantes.append(nome_restaurante)
    print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso')
    input('\nDê enter para voltar para o meu principal: ')
    main()

def listar_restaurantes():
    substituindo_subtitulo('Listando Restaurante')

    for nome_restaurante in restaurantes:
        print(f'- {nome_restaurante}')
    
    limpando_terminal()

def substituindo_subtitulo(texto):
    os.system('cls')
    print(texto)
    print()

def limpando_terminal():
    input('\nDê enter para voltar para o meu principal: ')
    main()
    
def main():
    os.system('cls')
    nome_do_programa()
    exibir_opcoes()
    escolher_opcoes()
    
if __name__ == '__main__':
  main()