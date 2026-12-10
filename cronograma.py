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

    opcao = input('Escolha uma opção\n> ').strip()

    if opcao == '1':
        print('-' * 30)
        print('CADASTRO DO USUÁRIO')
        print('-' * 30)

        while True:
            nome = input('Qual é o seu nome?\n> ').strip().title()
            if nome:
                break
            print('O nome não pode ficar vazio')

        ocupacao = input('Qual é a sua profissão ou ocupação?\n> ').strip()
        objetivo = input('Qual é seu principal objetivo?\n> ').strip()

        hora_acordar = input('Que horas você costuma acordar?\n> ').strip()
        hora_dormir = input('Que horas você costuma dormir?\n> ').strip()

        while True:
            horario_fixo = input('Possui horário fixo de trabalho ou estudo? (S/N)\n> ').strip().upper()
            if horario_fixo in ('S', 'N'):
                break
            print('Resposta inválida. Digite S ou N.')

        if horario_fixo == 'S':
            inicio = input('Horário de início:\n> ').strip()
            termino = input('Horário de término:\n> ').strip()
        else:
            inicio = 'Não informado'
            termino = 'Não informado'

        dias = input('Quais dias deseja organizar?\n> ').strip()

        while True:
            print('\nQue tipo de organização você prefere?')
            print('1 - Flexível\n2 - Rigorosa')
            escolha = input('> ').strip()
            if escolha == '1':
                organizacao = 'Flexível'
                break
            elif escolha == '2':
                organizacao = 'Rigorosa'
                break
            print('Opção inválida. Digite 1 ou 2.')

        print('-' * 30)
        print('CONFIRA SEUS DADOS')
        print('-'*30)

        print(f'Nome: {nome}')
        print(f'Ocupação: {ocupacao}')
        print(f'Objetivo: {objetivo}')
        print(f'Horário de acordar: {hora_acordar}')
        print(f'Horário de dormir: {hora_dormir}')
        print(f'Disponibilidade: {inicio} às {termino}')
        print(f'Dias disponíveis: {dias}')
        print(f'Organização: {organizacao}')

        while True:
            confirma = input('\nOs dados estão corretos? (S/N)\n> ').strip().upper()
            if confirma in ('S', 'N'):
                break
            print('Resposta inválida. Digite S ou N.')

        if confirma == 'S':
            print('\n' + '-' * 30)
            print('CADASTRO CONCLUÍDO')
            print('-' * 30)
        else:
            print('\nCadastro cancelado. Volte à opção 1 para refazer.')

    elif opcao == '2':

        continua = 'S'
        while continua == 'S':
            print('-' * 30)
            print('CADASTRO DE ATIVIDADES')
            print('-' * 30)

            while True:
                atividade = input('Nome da atividade:\n> ').strip()
                if atividade:
                    break
                print('O nome da atividade não pode ficar vazio')

            dia = input('Dia:\n> ').strip().upper()
            horario = input('Horário:\n> ').strip()
            duracao = input('Duração:\n> ').strip()

            while True:
                print('\nPRIORIDADE')
                print('1 - Alta\n2 - Média\n3 - Baixa')
                escolha = input('> ').strip()

                if escolha == '1':
                    prioridade = 'Alta'
                    break
                elif escolha == '2':
                    prioridade = 'Média'
                    break
                elif escolha == '3':
                    prioridade = 'Baixa'
                    break
                print('Opção inválida. Digite 1, 2 ou 3.')

            print('\n' + '-' * 30)
            print('ATIVIDADE CADASTRADA')
            print('-' * 30)

            print(f'Atividade: {atividade}')
            print(f'Dia: {dia}')
            print(f'Horário: {horario}')
            print(f'Duração: {duracao}')
            print(f'Prioridade: {prioridade}')

            while True:
                continua = input('\nDeseja adicionar outra atividade? (S/N)\n> ').strip().upper()
                if continua in ('S', 'N'):
                    break
                print('Resposta inválida. Digite S ou N.')
            
        print('\nRetomando ao menu principal...')

    elif opcao == '3':
        print('-' * 30)
        print('VISUALIZAR CRONOGRAMA')
        print('-' * 30)

        consulta = True

        while consulta:
            print('-' * 30)
            print('1 - Visualizar semana inteira')
            print('2 - Segunda-feira')
            print('3 - Terça-feira')
            print('4 - Quarta-feira')
            print('5 - Quinta-feira')
            print('6 - Sexta-feira')
            print('7 - Sábado')
            print('8 - Domingo')
            print('9 - Voltar ao menu principal')

            opcao_dia = input('\nEscolha a opção:\n> ').strip()

            if opcao_dia == '1':
                print('-' * 30)
                print('CRONOGRAMA SEMANAL')
                print('-' * 30)

                print('\nSEGUNDA-FEIRA')
                #em desenvolvimento
                print('\nTERÇA-FEIRA')
                #em desenvolvimento
                print('\nQUARTA-FEIRA')
                #em desenvolvimento
                print('\nQUINTA-FEIRA')
                #em desenvolvimento
                print('\nSEXTA-FEIRA')
                #em desenvolvimento
                print('\nSÁBADO')
                #em desenvolvimento
                print('\nDOMINGO')
                #em desenvolvimento

            elif opcao_dia == '2':
                print('-' * 30)
                print('SEGUNDA-FEIRA')
                print('-' * 30)

            elif opcao_dia == '3':
                print('-' * 30)
                print('TERÇA-FEIRA')
                print('-' * 30)
           
            elif opcao_dia == '4':
                print('-' * 30)
                print('QUARTA-FEIRA')
                print('-' * 30)

            elif opcao_dia == '5':
                print('-' * 30)
                print('QUINTA-FEIRA')
                print('-' * 30)

            elif opcao_dia == '6':
                print('-' * 30)
                print('SEXTA-FEIRA')
                print('-' * 30)

            elif opcao_dia == '7':
                print('-' * 30)
                print('SÁBADO')
                print('-' * 30)

            elif opcao_dia == '8':
                print('-' * 30)
                print('DOMINGO')
                print('-' * 30)

            elif opcao_dia == '9':
                print('Retornando ao menu principal')
                consulta = False
            else:
                print('\nOpção inválida!')
                print('Digite um número de 1 a 9.')

    elif opcao == '4':
        print('-' * 30)
        print('CONSULTAR PRIORIDADES')
        print('-' * 30)

        consulta = True

        while consulta:
            print('\n' + '-' * 30)
            print('1 - Alta prioridade')
            print('2 - Média prioridade')
            print('3 - Baixa prioridade')
            print('4 - Todas as prioridades')
            print('5 - Voltar ao menu principal')

            opcao_prioridade = input('\nEscolha uma opção:\n> ').strip()

            #em desenvolvimento
            if opcao_prioridade == '1':
                print('-' * 30)
                print('ALTA PRIORIDADE')
                print('-' * 30)

            elif opcao_prioridade == '2':
                print('-' * 30)
                print('MÉDIA PRIORIDADE')
                print('-' * 30)

            elif opcao_prioridade == '3':
                print('-' * 30)
                print('BAIXA PRIORIDADE')
                print('-' * 30)

            elif opcao_prioridade == '4':
                print('-' * 30)
                print('TODAS AS PRIORIDADES')
                print('-' * 30)

            elif opcao_prioridade == '5':
                print('\nRetornando ao menu principal...')
                consulta = False

            else:
                print('\nOpção inválida!')
                print('Escolha um número de 1 a 5')

    elif opcao == '5':

        menu_descanso = True

        while menu_descanso:
            print('-' * 30)
            print('HORÁRIOS DE DESCANSO')
            print('-' * 30)

            print('1 - Cadastrar horário de descanso')
            print('2 - Consultar horário de descanso')
            print('3 - Voltar ao menu principal')

            opcao_descanso = input('\nEscolha uma opção:\n> ').strip()

            if opcao_descanso == '1':
                print('-' * 30)
                print('CADASTRO DE DESCANSO')
                print('-' * 30)
                print('Vamos organizar seus momentos de descanso!')

                # Cadastro de início da pausa, término da pausa,
                # dia da semana e observações. 

                print('\nFuncionalidade em desenvolvimento...')  

            elif opcao_descanso == '2':
                print('-' * 30)
                print('HORÁRIOS DE DESCANSO')      
                print('-' * 30)    

                print('\nFuncionalidade em desenvolvimento...')

            elif opcao_descanso == '3':
                print('\nRetornando ao menu principal...')
                menu_descanso = False

            else:
                print('\nOpção inválida!')
                print('Selecione um número de 1 a 3.')  


    elif opcao == '6':
        print('-' * 30)
        print('CONCLUIR ATIVIDADE')
        print('-' * 30)

        menu_conclusao = True

        while menu_conclusao:
            print('-' * 30)
            print('1 - Marcar atividade como concluída')
            print('2 - Consultar atividades concluídas')
            print('3 - Voltar ao menu principal')

            opcao_conclusao = input('\nEscolha uma opção:\n> ').strip()

            if opcao_conclusao == '1':
                print('-' * 30)
                print('CONCLUIR ATIVIDADE')
                print('-' * 30)

                atividade = input('Selecione a atividade que deseja concluir:\n> ')

                # Atividades cadastradas aparecerão aqui

                print('\nFuncionalidade em desenvolvimento...')

            elif opcao_conclusao == '2':
                print('-' * 30)
                print('ATIVIDADES CONCLUÍDAS')
                print('-' * 30)

                print('\nFuncionalidade em desenvolvimento...')

            elif opcao_conclusao == '3':
                print('\nRetornando ao menu principal...')
                menu_conclusao = False

            else:
                print('\nOpção inválida!')
                print('Escolha uma opção de 1 a 3.')

    elif opcao == '7':
        print('-' * 30)
        print('RELATÓRIO')
        print('-' * 30)

        menu_relatorio = True

        while menu_relatorio:
            print('-' * 30)
            print('1 - Resumo das atividades')
            print('2 - Atividades concluídas')
            print('3 - Atividades pendentes')
            print('4 - Voltar ao menu principal')

            opcao_relatorio = input('\nEscolha uma opção:\n> ').strip()

            if opcao_relatorio == '1':
                print('-' * 30)
                print('RESUMO DAS ATIVIDADES')
                print('-' * 30)

                print('\nTotal de atividades: #')
                print('Atividades concluídas: #')
                print('Atividades pendentes: #')   

                # Indicadores serão implementados futuramente.
            
            elif opcao_relatorio == '2':
                print('-' * 30)
                print('ATIVIDADES CONCLUÍDAS')
                print('-' * 30)
                #Em desenvolvimento 

            elif opcao_relatorio == '3':
                print('-' * 30)
                print('ATIVIDADES PENDENTES') 
                print('-' * 30) 

                #Em desenvolvimento

            elif opcao_relatorio == '4':
                print('\nVoltando ao menu principal...')
                menu_relatorio = False

            else:
                print('\nOpção inválida!')
                print('Escolha uma opção de 1 a 4.')
            
    elif opcao == '8':
        print('-' * 30)
        print('REORGANIZAR TAREFAS')
        print('-' * 30)

        menu_reorganizacao = True

        while menu_reorganizacao:
            print('-' * 30)
            print('1 - Consultar tarefas pendentes')
            print('2 - Reorganizar tarefas')
            print('3 - Voltar ao menu principal')

            opcao_reorganizacao = input('\nEscolha uma opção:\n> ').strip()

            if opcao_reorganizacao == '1':
                print('-' * 30)
                print('TAREFAS PENDENTES')
                print('-' * 30)

                #Em desenvolvimento

            elif opcao_reorganizacao == '2':
                print('-' * 30)
                print('REORGANIZAR TAREFAS')
                print('-' * 30)

                #Funcionalidades: reorganizar e encontrar novos horários

            elif opcao_reorganizacao == '3':
                print('\nVoltando ao menu principal...')
                menu_reorganizacao = False

            else:
                print('\nOpção inválida!')
                print('Escolha uma opção de 1 a 3.')

    elif opcao == '9':
        print('\nEncerrando o programa...')
        print('Obrigado por utilizar o cronograma!')
    else:
        print('\nOpção inválida! Tente novamente.')