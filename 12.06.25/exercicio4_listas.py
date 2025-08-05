import random
lista_nome=[]
sorteados=[]
while True:
    resp=str(input('Digite os nomes para o sorteio: ("1" para sair): ')).upper()
    if resp=='1':
        break
    lista_nome.append(resp)
while lista_nome:
    sort=random.choice(lista_nome)
    sorteados.append(sort)
    lista_nome.remove(sort)
print(sorteados)
