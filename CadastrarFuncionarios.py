from tabulate import tabulate #Biblioteca tabulate para formatar a lista de forma tabular, criando uma tabela visual organizada no terminal
import locale #Biblioteca locale para formatar valores monetários no padrão brasileiro, 
#com pontos de milhar e vírgula decimal, garantindo exibição correta dos valores de salário
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8') #Configura o formato regional para o padrão brasileiro

#Lista vazia onde serão armazenados os dicionários com os dados dos funcionários
funcionarios = []

#Função responsável por cadastrar novos funcionários na lista
def cadastrar_funcionario(lista):
    nome = input("\nNome do funcionário: ")
    cargo = input("Cargo do funcionário: ")
    salario = float(input("Salário do funcionário: R$ "))

    #Criação de um dicionário com os dados coletados
    funcionario = {
        'nome': nome,
        'cargo': cargo,
        'salario': salario,
    }
    
    #Adiciona o dicionário do funcionário à lista principal
    lista.append(funcionario)
    print(f"\nFuncionário {nome} cadastrado com sucesso!")

#Função que exibe todos os funcionários cadastrados em formato de tabela
def listar_funcionarios(lista):
    #Verifica se a lista está vazia antes de tentar exibir
    if not lista:
        print("Nenhum funcionário cadastrado.")
        return

    print()
    print("Lista de Funcionários Cadastrados:")

    #Criação de uma lista auxiliar para armazenar os dados formatados
    tabela = []
    for funcionario in lista:
        item = funcionario.copy() #Cria uma cópia independente do dicionário original para evitar alterações nos dados reais

        #Formata o valor do salário para o formato de moeda brasileira
        salario_formatado = locale.currency(item["salario"], grouping=True)

        #Adiciona os dados formatados (nome, cargo, salário) à tabela
        tabela.append([item["nome"], item["cargo"], salario_formatado])
    
    #Exibe a tabela formatada com cabeçalhos personalizados
    print(tabulate(tabela, headers=['Nome', 'Cargo', 'Salário'], tablefmt='grid'))

#Função que permite buscar funcionários pelo nome
def buscar_funcionario_por_nome(lista):
    nome_busca = input("\nDigite o nome do funcionário a ser buscado: ").lower()

    #Cria uma lista vazia que armazenará os resultados encontrados
    encontrados = []

    #Percorre todos os funcionários cadastrados
    for funcionario in lista:
        #Obtém o nome do funcionário e transforma em minúsculas para evitar erros de comparação por diferença de maiúsculas/minúsculas
        nome_do_funcionario = funcionario['nome']
        nome_minusculo = nome_do_funcionario.lower()

        #Compara o nome digitado com o nome do funcionário
        if nome_minusculo == nome_busca:
            encontrados.append(funcionario)

    #Exibe os resultados encontrados
    if encontrados:
        print("\nFuncionário(s) encontrado(s):")
        tabela = []
        for funcionario in encontrados:
            item = funcionario.copy() #Cria cópia para formatação sem alterar o original
            item["salario"] = locale.currency(item["salario"], grouping=True) #Formata o salário como moeda
            tabela.append([item["nome"], item["cargo"], item["salario"]])
        
        #Exibe a tabela com os resultados
        print(tabulate(tabela, headers=['Nome', 'Cargo', 'Salário'], tablefmt='grid'))
    else:
        print(f"\nNenhum funcionário encontrado com o nome '{nome_busca}'.")

#Função que calcula a média salarial de todos os funcionários cadastrados
def calcular_media_salarial(lista):
    #Verifica se há funcionários antes de realizar o cálculo
    if not lista:
        print("Nenhum funcionário cadastrado para calcular a média salarial.")
        return

    #Calcula a soma total dos salários
    total_salario = 0.0
    for funcionario in lista:
        salario_atual = funcionario['salario']
        total_salario = total_salario + salario_atual

    #Divide o total pela quantidade de funcionários para obter a média
    media_salarial = total_salario / len(lista)

    #Formata a média salarial no padrão monetário brasileiro
    media_formatada = locale.currency(media_salarial, grouping=True)
    print(f"\nMédia salarial dos funcionários: {media_formatada}")

#Função principal responsável pelo menu de opções e controle do programa
def menu(lista):
    while True:
        #Exibição das opções disponíveis para o usuário
        print("\nMenu de Cadastro de Funcionários")
        print("1. Cadastrar Funcionário")
        print("2. Listar Funcionários")
        print("3. Buscar Funcionário por Nome")
        print("4. Calcular Média Salarial")
        print("5. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cadastrar_funcionario(lista)
        elif escolha == '2':
            listar_funcionarios(lista)
        elif escolha == '3':
            buscar_funcionario_por_nome(lista)
        elif escolha == '4':
            calcular_media_salarial(lista)
        elif escolha == '5':
            print("\nSaindo do programa...")
            print("Programa encerrado.\n")
            break
        else:
            print("Opção inválida. Tente novamente.")

#Chamada da função principal que inicia a execução do programa
menu(funcionarios)