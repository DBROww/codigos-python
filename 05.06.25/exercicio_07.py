for i in range (5,101):
    if i%7==0 and i%5!=0: # o '%' serve para pegar o resto da divisão 2/1=0 3/2=1.5 {3%2=5}
        print(i)