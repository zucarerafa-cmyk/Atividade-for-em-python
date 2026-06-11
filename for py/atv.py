vendedores = int (input("Digite o número de vendedores da equipe: "))
dias = int (input("Digite o número de dias a ser analisado: "))

totalEquipe = 0
melhorVendedor = "" 
melhorVenda = 0

for vendedor in range (vendedores):
    nome = input("Digite o nome do vendedor: ")

    totalVendas = 0
    folgas = 0

    for dia in range (dias):
        valorVendido = float (input("Digite o valor vendido no dia: "))
        
        totalVendas = totalVendas + valorVendido
        
        if valorVendido == 0:
            folgas = folgas + 1

    semanas = dias / 7
    mediaSemanal = totalVendas / semanas
    mediaDiaria = totalVendas / dias

    totalEquipe = totalEquipe + totalVendas

    if totalVendas > melhorVenda:
        melhorVenda = totalVendas
        melhorVendedor = nome

    print("Relatório do vendedor:")       
    print("Nome do vendedor: ", nome)
    print("Total vendido na semana: ", mediaSemanal)
    print("Média de vendas por dia analisado: ", mediaDiaria)
    print("Dias de folga: ", folgas)

print("Relatório geral:")
print("Total vendido pela equipe: ", totalEquipe)
print("Vendedor com melhor desempenho semanal: ", melhorVendedor)
print("Melhor venda: ", melhorVenda)

    

    
     

