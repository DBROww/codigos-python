#mostrando a lista criada no exercicio 1
pasta='PYTHON\\29.07.25\\nomes.txt'
copia='PYTHON\\29.07.25\\copia.txt'
with open(pasta,'r') as arquivo:
    conteudo = arquivo.read()
#copiando conteudo
with open(copia, 'a') as arquivo:
    arquivo.write(f'{conteudo}') 
print('Conteúdo copiado para copia.txt!')