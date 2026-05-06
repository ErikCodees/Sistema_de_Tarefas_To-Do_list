tarefas = []

while True:
    print('\n--- MENU ---')
    print('1- Adicionar tarefas')
    print('2- Listar Tarefas')
    print('3- Concluir Tarefas')
    print('4- Remover tarefas')
    print('5- sair')

    opcao = input('Escolha: ')

    # ================= ADICIONAR =================
    if opcao == '1':
        nome = input('Digite a tarefa: ')
        tarefas.append(nome)

    # ================= LISTAR =================
    elif opcao == '2':
        if len(tarefas) == 0:
            print('Nenhuma tarefa')
        else:
            for i, tarefa in enumerate(tarefas):
                print(f"{i+1} - {tarefa}")

    # ================= CONCLUIR =================
    elif opcao == '3':
        try:
            indice = int(input('Qual concluir? ')) - 1

            if 0 <= indice < len(tarefas):
                tarefas[indice] = "[OK] " + tarefas[indice]
                print('Concluída!')
            else:
                print('Inválido')

        except ValueError:
            print('Digite apenas números!')

    # ================= REMOVER =================
    elif opcao == '4':
        try:
            indice = int(input('Qual remover? ')) - 1

            if 0 <= indice < len(tarefas):
                confirmacao = input(f"Tem certeza que deseja remover '{tarefas[indice]}'? (s/n): ")

                if confirmacao.lower() == 's':
                    tarefas.pop(indice)
                    print('Removida!')
                else:
                    print('Cancelado')
            else:
                print('Índice inválido')

        except ValueError:
            print('Digite apenas números!')

    # ================= SAIR =================
    elif opcao == '5':
        print('Saindo...')
        break

    else:
        print('Opção inválida')