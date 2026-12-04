print("-" * 36)
print("| .: sistema de notas escolares :. |")
print("-" * 36)

alunos=[]

def cadastrar():
    print("iniciando cadastro......")
    while (True):
        try:
         aluno=input("digite o nome do aluno: ")
         break
        except ValueError:
         print("erro: opção invalida, tente novamente") 
         continue
    alunos.append(aluno.upper())
    print("\n ")

def listar():
    for i in range(len(alunos)):
        print(f"\n{i+1} - {alunos[i]}")
        print("\n ")

def ordenar():
    if len(alunos)==0:
        print("nenhum aluno cadastrado")
        return
    else:
        alunosOrder=alunos.copy()
        alunosOrder.sort()
        for i in range(len(alunosOrder)):
            print(f"{i+1} - {alunosOrder[i]}")

def editar():
    if len(alunos)==0:
        print("nenhum aluno cadastrado")
        return
    else:
        listar()
    while (True):
        try:
         indice=int(input("digite o num. do aluno:  "))
         break
        except ValueError:
         print("erro: opção invalida, tente novamente") 
        continue
    print(f"sua escolha foi: {alunos[indice-1]}")
    confirmação=int(input("deseja realmente atualizar o nome do aluno?  \n1-sim  \n2-não  \nescolha: "))
    if confirmação==1:
        aluno=input("digite o nome do aluno: ")
        alunos[indice-1]=aluno.upper()
        print("\n ")
            
def deletar():
    if len(alunos)==0:
        print("nenhum aluno cadastrado")
        return
    else:
        listar()
    while (True):
        try:
            indice=int(input("digite o num. do aluno:  "))
            break
        except ValueError:
            print("erro: opção invalida, tente novamente") 
            continue
    print(f"sua escolha foi: {alunos[indice-1]}")
    confirmação=int(input("deseja realmente apagar o cadastro do aluno?  \n1-sim  \n2-não  \nescolha: "))
    if confirmação==1:
        alunos.remove(alunos[indice-1])
        print("\n ")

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
            deletar()
        case 4:
            print("listar cadastro")
            opLista=int(input("\n1 para listar  \n2 listar crecente \ndigite aqui:"))
            print("\n")
            if opLista==1:
               listar()
            elif opLista==2:
                ordenar()
                print("\n")
            else:
                print("opcção invalida...")

    if op!=9:
        continue
    else:
        print("\napp encerrado pelo usuario\n")
        break





