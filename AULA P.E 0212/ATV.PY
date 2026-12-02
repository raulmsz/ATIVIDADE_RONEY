#Exercício 1: Lendos Arquivos CVS OK!
#Exercício 2: Acessando Campos OK!
#Exercício 3: Filtrando Dados do CSV


import csv #USANDO A BIBLIOTECA CSV

# with open('alunos.csv','r', encoding='utf-8') as arquivo:
#     leitor = csv.reader(arquivo) 

#     cabecalho = next(leitor) 
    
#     for linha in leitor: 
#         print(linha) 
#         nome = linha[0] 
#         curso = linha[1]

#         print(nome, curso)


with open('alunos.csv','r', encoding='utf-8') as arq:
    ler = csv.reader(arq)

    pular_cabecalho = next(ler)
    alunos_ADS = 0
    for linn in ler:
    #    print(linn)
       nome = linn[0] 
       curso = linn[1]
       idade = linn[2]

       if curso == "ADS":
          alunos_ADS = alunos_ADS + 1
          print(nome)
    print('O total de alunos de ADS são: ',alunos_ADS)

