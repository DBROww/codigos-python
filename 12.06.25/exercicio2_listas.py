lista=[]
while True:
    resp=str(input('Digite palavras e eu direi quantas vezes você digitou uma mesma palavra de sua escolha ("0" para sair): '))
    if resp=='0':
        break
    lista.append(resp)
escolha=str(input('Qual palavra você quer ver a quantidade? '))
quantidade=lista.count(escolha)
print(f'Você digitou {quantidade} vezes a palavra {escolha}')
