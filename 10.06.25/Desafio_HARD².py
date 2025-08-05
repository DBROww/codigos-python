while True:
    acerto=0
    erro=0
    n=int(input('Digite um número inteiro que você queira treinar a tabuada: '))
    print(f'TABUADA DO {n}')
    for i in range(1,11):
        resp=int(input(f'{i} X {n} = '))
        if resp==i*n:
            print('Resposta correta!')
            acerto+=1
        else:
            erro+=1
            print('Vish, infelizmente você errou meu nobre :(')
            print(f'A resposta certa é {i*n}')
    if acerto==10:
        print('Gabaritou essa em, parabéns!')
    else:
        print(f'Você teve um total de {acerto} acertos e {erro} erros!')
    print()
    confirma=str(input('Deseja ver outra tabuada? s/n ')).lower()
    print()
    if confirma!='s':
        break