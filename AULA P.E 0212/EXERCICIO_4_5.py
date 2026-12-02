import csv

# with open('produtos.csv', 'r', encoding='utf-8') as arquivo:
#     leitura = csv.reader(arquivo)

#     cabecalho = next(leitura)
#     print(cabecalho)

#     valor_acumulado = 0
#     for linha in leitura:
#         produto = linha[0]
#         quantidade = int(linha[1])
#         preco = float(linha[2])

#         valor_total = (quantidade * preco)
#         valor_acumulado += valor_total
#         print('o valor total é:', valor_total)

#         print(f'O valor de',produto,' e:', preco,'e o valor total acumulado e: ',valor_acumulado)

situacao = []
with open('alunos_2.csv','r', encoding='utf-8') as arquivo:
     lei = csv.reader(arquivo)
     cabe = next(lei)
    
     for ll in lei:
        nome = ll[0]
        discipina = ll[1]
        nota = float(ll[2])
        

        resultado = 'Aluno aprovado!' if nota >= 7 else 'Aluno reprovado!'
        situacao.append([ll[0], ll[1], nota, resultado])
        # guarda_notas(nota)


with open('resultados.csv', 'w', newline='', encoding='utf-8') as archive:
    letramento = csv.writer(archive)
    letramento.writerows(situacao)
