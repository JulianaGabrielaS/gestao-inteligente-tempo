print('-' * 30)
print(' GESTÃO INTELIGENTE DE TEMPO ')
print('-' * 30)

opcao = ' '

while opcao != '9':
    print('-' * 30)
    print(f"{'MENU':^30}")
    print('-' * 30)

    print('1 - Cadastrar usuário')
    print('2 - Cadastrar atividades')
    print('3 - Visualizar cronograma')
    print('4 - Consultar prioridades')
    print('5 - Horários de descanso')
    print('6 - Concluir atividade')
    print('7 - Relatório')
    print('8 - Reorganizar tarefa')
    print('9 - Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        print('CADASTRO DO USUÁRIO')
    elif opcao == '2':
        print('CADASTRO DE ATIVIDADES')
    elif opcao == '3':
        print('VISUALIZAR CRONOGRAMA')
    elif opcao == '4':
        print('CONSULTAR PRIORIDADES')
    elif opcao == '5':
        print('HORÁRIOS DE DESCANSO')
    elif opcao == '6':
        print('CONCLUIR ATIVIDADE')
    elif opcao == '7':
        print('RELATÓRIO')
    elif opcao == '8':
        print('REORGANIZAR TAREFA')
    elif opcao == '9':
        print('Encerrando o programa....')
    else:
        print('Opção inválida')