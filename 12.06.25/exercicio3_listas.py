lista=[]
lista2=[]
lista3=[]
while True:
    resp = int(input('Digite um número inteiro ("0" para sair): '))
    if resp==0:
        break
    lista.append(resp)
for i in lista:
    if lista.count(i)>=2:
        if i not in lista2:
            lista2.append(i)  
    else:
        lista3.append(i)
lista2.sort()
lista3.sort()
lista.sort()
print(f'Estes foram os numeros digitados em ordem crescente: {lista} ')
print(f'Estes foram os números que se repetiram: {lista2}')
print(f'Estes são os números que não se repetiram: {lista3}')
