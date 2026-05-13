from funcoes import *

opcao = 0

while opcao != 9:

    print("\nMENU")
    print("1 - Cadastrar aluno")
    print("2 - Mostrar alunos e notas")
    print("3 - Mostrar quantidade de alunos")
    print("4 - Mostrar maior nota")
    print("5 - Mostrar menor nota")
    print("6 - Mostrar média das notas")
    print("7 - Mostrar alunos aprovados")
    print("8 - Pesquisar ou alterar nota")
    print("9 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        cadastrar_aluno()

    elif opcao == 2:
        mostrar_alunos()

    elif opcao == 3:
        quantidade_alunos()

    elif opcao == 4:
        maior_nota()

    elif opcao == 5:
        menor_nota()

    elif opcao == 6:
        media_notas()

    elif opcao == 7:
        alunos_aprovados()

    elif opcao == 8:

        print("\n1 - Pesquisar aluno")
        print("2 - Alterar nota")

        escolha = int(input("Escolha uma opção: "))

        if escolha == 1:
            pesquisar_aluno()

        elif escolha == 2:
            alterar_nota()

        else:
            print("Opção inválida.")

    elif opcao == 9:
        print("Programa encerrado.")

    else:
        print("Opção inválida.")