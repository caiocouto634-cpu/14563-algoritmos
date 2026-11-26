#Exercício - Controle de Estoque

# Desenvolva um programa em Python que receba o nome de um produto e armazene em uma lista as quantidades vendidas nos últimos 4 meses.

# O programa deve:

# Solicitar o nome do produto.
# Receber as quantidades vendidas em cada um dos 4 meses e armazená-las em uma lista.
# Calcular a média de vendas do período.
# Receber a quantidade atual em estoque.
# Exibir o nome do produto, a média de vendas e o estoque atual.
# Classificar a situação do estoque de acordo com as regras:
# Estoque Adequado: média de vendas ≤ estoque atual.
# Estoque Baixo: média de vendas > estoque atual e estoque atual > 0.
# Produto Esgotado: estoque atual = 0.
# Apresentar a situação final do produto.

print("-" * 30)
print("|  .: controle de estoque :. |")
print("-" * 30)

produto=input("\ndigite o nome do produto:")

vendas=[]

for i in range(4):
    quantidade=int(input(f"digite a quantidade vendida no mês {i+i}: "))
    vendas.append(quantidade) #apped add valor ao final do vetor

estoque_atual=int(input("digite a quantidade atual do estoque: "))

media_vendas=sum(vendas)/len(vendas)
total_vendas=sum(vendas)
maior_venda=max(vendas)
menor_venda=min(vendas)

if estoque_atual==0:
    situação="produto esgotado"
elif media_vendas>estoque_atual and estoque_atual>0:
    situação="estoque baixo"
else:
 situação= "estoque adequado"


print("\n---- relatorio de estoque ----")
print(f"produto: {produto}")
print(f"media de vendas: {media_vendas}")
print(f"total de vendas: {total_vendas}")
print(f"maior venda: {maior_venda}")
print(f"menor venda: {menor_venda}")
print(f"estoque atual: {estoque_atual}")
print(f"situação: {situação}")