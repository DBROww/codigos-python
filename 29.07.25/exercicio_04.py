#Criando pasta
pasta='PYTHON\\29.07.25\\arquivotop.txt'
#coletando a data da lista
i=0
import os
from datetime import date
data=date.today()
with open( pasta, "a") as arquivo:
    arquivo.write(f'LISTA DE {data} \n')
#pedindo nomes e adicionando a lista
print('***BEM-VINDO AO LISTADOR DE NOMES E NOTAS 👍***')
while True:
    nomes=str(input('Digite o nome ("sair" para sair): ')).upper()
    if nomes=="SAIR":
        break
    else:
        nota=str(input('Digite a nota final do aluno: '))
        os.system('cls')
        i+=1
        with open( pasta, "a") as arquivo:
            arquivo.write(f'{i}:{nomes} = {nota}\n')
with open( pasta, "a") as arquivo:
    arquivo.write('\n')
print('Os nomes foram arquivados.')
#imprimindo o arquivo
with open(pasta,'r') as arquivo:
    conteudo = arquivo.read()
print(conteudo)
