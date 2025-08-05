while True:
    n=int(input('Olá! Você deseja ver que tabuada de 1 até 10?'))
    print(f'TABUADA DO {n}')
    for i in range(1,11):
        print(f'{i} X {n} = {n*i}')
    print()
    resp=input('Deseja ver outra tabuada? s/n ').lower()
    if resp != 's':
        break
    