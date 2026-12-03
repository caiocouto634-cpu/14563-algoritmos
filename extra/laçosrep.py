print("-" * 36)
print("| exercicios de laços de repetição |")
print("-" * 36)

print("\nlaço for/para\n")
for i in range(10):
    print(f"{i+1} volta")

print("\nlaços de repetição condicionais")
print("- laço while/enquanto -")
op1=0
while op1==0: #continuara no mesmo ponto conforme a resposta informada
    print("para saltar para o do while digite 1 ou 0 para continuar")
    op1=int(input("digite 0 ou 1: "))

    print("- laço while/enquanto -")
    while True:
        print("para encerrar o exercicio digite 1 ou 0 para continuar: ")
        op2=int(input("digite 1 ou 0"))
        if op2==0:
            continue
        else:
            print("\nexercicios de laços encerrado pelo usuario")
            break