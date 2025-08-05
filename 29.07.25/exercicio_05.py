#CRIANDO ARQUIVO
presenca='PYTHON\\29.07.25\\listachamada.txt'
#IMPORTANTDO DATA E HORA E DEFININDO FUNÇÕES
from datetime import date
import datetime 
import os
#FUNÇÕES
def espacolista():
     with open(presenca, "a") as arquivo:
          arquivo.write('\n')
def lista():
    with open(presenca, 'r') as arquivo:
        conteudo = arquivo.read()
        print(conteudo)
def menu():
    print('=== Sistema de Presença ===')
    print('[1] Registrar presença \n[2] Ver lista de presença \n[0] Sair')

with open(presenca, "a") as arquivo:
            arquivo.write(f'===LISTA DE CHAMADA===\n')
#INICIANDO CÓDIGO
while True:
    data=datetime.datetime.now()
    dataBR=data.strftime("%d/%m/%Y")
    hora=data.strftime('%H:%M:%S')
    os.system ('cls')
    menu()
    resp=int(input())
    if resp==0:
        espacolista()
        break
    elif resp==1:
        os.system ('cls')
        nomes=str(input('Digite o nome do aluno presente: '))
        with open(presenca, "a") as arquivo:
            arquivo.write(f'Aluno: {nomes} - PRESENTE DIA {dataBR} AS {hora}\n')
    elif resp==2:
        os.system('cls')
        lista()
        rep=str(input('Deseja proseguir ao menu? s/n ')).upper()
        if rep=="N":
            espacolista()
            break
    else:
        print('Desculpe, não temos esta opção! \n(APERTE QUALQUER TECLA PARA PROSSEGUIR)')
        