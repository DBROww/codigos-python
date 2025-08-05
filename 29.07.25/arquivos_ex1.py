#NOME DO ARQUIVO 
nome_do_arquivo = "PYTHON\\29.07.25\\exemplo.txt"

with open( nome_do_arquivo, "w") as arquivo:
    #ESCREVENDO NO ARQUIVO
    arquivo.write('Hello,SESI!\n')
    arquivo.write('Segunda linha de texto. \n')

#ADICIONANDO LINHA
nome_do_arquivo = "PYTHON\\29.07.25\\exemplo.txt"

with open( nome_do_arquivo, "a") as arquivo:
    #ESCREVENDO NO ARQUIVO
    arquivo.write('Linha adicionada ao final do arquivo \n')

#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open(nome_do_arquivo, 'r') as arquivo:
    #LENDO O CONTEÚDO DO ARQUIVO
    conteudo = arquivo.read()
#IMPRIMINDO O ARQUIVO
print(conteudo)