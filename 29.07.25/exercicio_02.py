#mostrando a lista criada no exercicio 1
pasta='PYTHON\\29.07.25\\nomes.txt'
print('Estes são os nomes que constam no arquivo: nomes.txt \n')
with open(pasta,'r') as arquivo:
    conteudo = arquivo.read()
#IMPRIMINDO O ARQUIVO
print(conteudo)
