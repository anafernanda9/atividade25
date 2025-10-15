# Crie um programa que pergunte a quantidade de um produto em estoque. Se for igual a 0,
#  exiba “Produto esgotado.” Se for até 5, exiba “C” Caso contrário, exiba
#  “Estoque normal.”
quantidade_produtos= input("digite a quantidade de produtos no estoque")
if quantidade_produtos== 0 :
    print("Produto esgotado.")
elif quantidade_produtos==5:
    print("Estoque baixo.")
else:
    print("Estoque normal")
    