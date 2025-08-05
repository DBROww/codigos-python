lista = []
soma=0
maior=0
menor=999**99
produto=1
while True:
    resp = int(input('Digite um número inteiro ("0" para sair): '))
    if resp==0:
        break
    lista.append(resp)
    soma+=resp
    produto=produto*resp
    if resp>maior:
        maior=resp
    if resp<menor and resp<=maior:
        menor=resp
print(f'Esses foram os numeros digitados: {lista} a soma de todos os numeros é: {soma} o produto de todos é: {produto}.')
print(f'O maior número digitado foi {maior} e o menor foi {menor}.')
