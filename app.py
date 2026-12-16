import os 

restaurantes = [

    {'nome':'LifeBox', 'Categoria': 'Hamburgueria', 'Ativo': False},
    {'nome': '3L', 'Categoria': 'Pizzeria', 'Ativo': True},
    {'nome': 'TonaRua', 'Categoria':'Podrão', 'Ativo': False}            
]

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
    print('3. Alterar Status do Restaurante')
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
            alterar_status()

        elif(valor_escolhido == 4):
            finalizar_app()
        
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()

def finalizar_app ():
    substituindo_subtitulo('Encerrando Programa')

def opcao_invalida():
    substituindo_subtitulo ('Valor invalido')
    limpando_terminal()

def cadastrar_restaurante():
    substituindo_subtitulo('Cadastro de novos restaurantes\n')
    nome_restaurante = (input(f'Digite o nome do Restaurante que deseja cadastrar: '))
    categoria = (input(f'Digite aqui a Categoria do restaurante {nome_restaurante}: '))
    dados_do_restaurante = ({'nome': nome_restaurante, 'Categoria': categoria, 'Ativo': False})

    restaurantes.append(dados_do_restaurante)

    # Essa linha abaixo, a palavra append funciona para adicionar a lista. 


    print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso')
    input('\nDê enter para voltar para o meu principal: ')
    main()

def listar_restaurantes():
    substituindo_subtitulo('Listando Restaurante')

    print (f'{'Nome'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status.'}')

    for nome_restaurantes in restaurantes:

        restaurante = nome_restaurantes ['nome']
        categoria = nome_restaurantes ['Categoria']
        ativo = 'Ativido' if nome_restaurantes ['Ativo'] else 'Desativado' # isso se chama Ternanrio 
        
        print(f'- {restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    
    limpando_terminal()

def substituindo_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def limpando_terminal():
    input('\nDê enter para voltar para o meu principal: ')
    main()


def alterar_status():
    substituindo_subtitulo('Alterando Status')

    nome_restaurante =(input('Digite o nome do restaurante que deseja alterar o status: '))
    restaurante_encontrado = False

    for restaurante in restaurantes:

        if nome_restaurante == restaurante ['nome']:
            restaurante_encontrado = True
            restaurante ['Ativo'] = not restaurante ['Ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com Sucesso ' if restaurante ['Ativo'] else f'O restaurante {nome_restaurante} foi desativado com Sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print(f'Não encontramos este nome {nome_restaurante} de Restaurante')
          
    limpando_terminal()


def main():
    os.system('cls')
    nome_do_programa()
    exibir_opcoes()
    escolher_opcoes()
    
if __name__ == '__main__':
  main()