while True:
    resp=str(input('Baleia é um animal mamífero? ')).upper()
    if resp!='SIM':
        print('Resposta incorreta tente novamente')
        continue
    else:
        print('Correto meu nobre!')
    break
    
