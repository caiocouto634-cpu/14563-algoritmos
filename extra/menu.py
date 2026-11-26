print("-" * 26)
print("|  .: menu de sistema :. |")
print("-" * 26)

while (True):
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
        case 2:
            print("iniciar edição")
        case 3:
            print("deletar cadastro")
        case 4:
            print("listar cadastro")

    if op!=9:
        continue
    else:
        print("\napp encerrado pelo usuario\n")
        break