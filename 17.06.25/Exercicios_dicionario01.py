tradutor={'batata': 'potato', 'queijo': 'cheese', 'maçã': 'apple', 'feliz': 'happy', 'misericórdia': 'mercy' }
while True:
    resp=str(input('Digite alguma palavra e direi sua tradução em inglês ("1" para sair): ')).lower()
    if resp=='1':
        break
    elif resp in tradutor:
        print(f'A palvara {resp} em inglês é {tradutor[resp]}') 
    else:
        print('Desculpe ainda não temos esta palavra em nosso dicionário, ou você a digitou de forma incorreta.')
