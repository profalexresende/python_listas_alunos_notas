from dados import nomes, notas

# FUNÇÃO PARA CADASTRAR ALUNO
def cadastrar_aluno():

    continuar = "s"

    while continuar == "s":

        nome = input("Digite o nome do aluno: ")
        nota = float(input("Digite a nota do aluno: "))

        nomes.append(nome)
        notas.append(nota)

        print("Aluno cadastrado com sucesso.")

        continuar = input("Deseja cadastrar outro aluno? (s/n): ")


# FUNÇÃO PARA MOSTRAR ALUNOS E NOTAS
def mostrar_alunos():

    if len(nomes) == 0:
        print("Nenhum aluno cadastrado.")

    else:
        print("\nLISTA DE ALUNOS")

        for i in range(len(nomes)):
            print(f'{nomes[i]}: {notas[i]}')

# FUNÇÃO PARA MOSTRAR QUANTIDADE DE ALUNOS
def quantidade_alunos():
    print("\nQuantidade de alunos:")
    print(len(nomes))


# FUNÇÃO PARA MOSTRAR MAIOR NOTA
def maior_nota():

    if len(notas) == 0:
        print("Nenhuma nota cadastrada.")

    else:
        print("\nMaior nota:")
        print(max(notas))


# FUNÇÃO PARA MOSTRAR MENOR NOTA
def menor_nota():

    if len(notas) == 0:
        print("Nenhuma nota cadastrada.")

    else:
        print("\nMenor nota:")
        print(min(notas))


# FUNÇÃO PARA MOSTRAR MÉDIA
def media_notas():

    if len(notas) == 0:
        print("Nenhuma nota cadastrada.")

    else:
        media = sum(notas) / len(notas)

        print("\nMédia das notas:")
        print(media)


# FUNÇÃO PARA MOSTRAR ALUNOS APROVADOS
def alunos_aprovados():

    if len(notas) == 0:
        print("Nenhuma nota cadastrada.")

    else:
        print("\nAlunos com nota maior ou igual a 7:")

        for i in range(len(nomes)):
            if notas[i] >= 7:
                print(f'{nomes[i]}: {notas[i]}')


# FUNÇÃO PARA PESQUISAR ALUNO
def pesquisar_aluno():

    if len(nomes) == 0:
        print("Nenhum aluno cadastrado.")

    else:
        pesquisa = input("Digite o nome do aluno: ")

        if pesquisa in nomes:
            posicao = nomes.index(pesquisa)

            print("Nota do aluno:")
            print(notas[posicao])

        else:
            print("Aluno não encontrado.")


# FUNÇÃO PARA ALTERAR NOTA
def alterar_nota():

    if len(nomes) == 0:
        print("Nenhum aluno cadastrado.")

    else:
        aluno = input("Digite o nome do aluno: ")

        if aluno in nomes:
            posicao = nomes.index(aluno)

            nova_nota = float(input("Digite a nova nota: "))

            notas[posicao] = nova_nota

            print("Nota alterada com sucesso.")

        else:
            print("Aluno não encontrado.")