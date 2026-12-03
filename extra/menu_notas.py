print("-" * 36)
print("| .: sistema de notas escolares :. |")
print("-" * 36)

alunos=[]

def cadastrar():
    print("iniciando cadastro......")
    aluno=input("digite o nome do aluno: ")
    alunos.append(aluno.upper())

def listar():
    for i in range(len(alunos)):
        print(f"{i+1} - {alunos[i]}")
        print("\n ")

def editar():
    if len(alunos)==0:
        print("nenhum aluno cadastrado")
        return
    else:
        listar()
        indice=int(input("digite o num. do aluno:  "))
        print(f"sua escolha foi: {alunos[indice-1]}")
        confirmação=int(input("deseja realmente atualizar o nome do aluno?  \n1-sim  \n2-não  \nescolha: "))
        if confirmação==1:
            aluno=input("digite o nome do aluno: ")
            alunos[indice-1]=aluno.upper()

while (True):
    print("--__MENU__--")
    print("1 - cadastrar")
    print("2 - editar")
    print("3 - deletar")
    print("4 - exibir")
    print("9 - sair")
    try:
       op=int(input("digite a opção desejada: "))
    except ValueError:
        print("erro: opção invalido, tente novamente")  
        continue

    if op>4 and op<9 or op>9 or op<1:
        print("erro: opção invalido, tente novamente")  
        continue

    match op:
        case 1:
            print("iniciar cadastro")
            cadastrar()
        case 2:
            print("iniciar edição")
            editar()
        case 3:
            print("deletar cadastro")
        case 4:
            print("listar cadastro")
            listar()

    if op!=9:
        continue
    else:
        print("\napp encerrado pelo usuario\n")
        break





