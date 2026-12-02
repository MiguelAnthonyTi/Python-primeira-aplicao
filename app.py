import os 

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
            print('Cadastrar Restaurante')

        elif (valor_escolhido == 2):
            print('Listar Restaurantes')

        elif(valor_escolhido == 3):
            print('Ativar Restaurante')

        elif(valor_escolhido == 4):
            finalizar_app()
        
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def finalizar_app ():
    os.system('cls')
    print('Encerrando Programa')

def opcao_invalida():
    print('Valor invalido!\n ')
    input('Digite alguma uma tecla para voltar ao menu:')
    main()
    

def main():
    os.system('cls')
    nome_do_programa()
    exibir_opcoes()
    escolher_opcoes()
    
if __name__ == '__main__':
  main()