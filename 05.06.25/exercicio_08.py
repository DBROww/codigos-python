soma=0
maior=0
menor=99**999999
print('Olá, digite 7 números!')
for i in range(7):
    n=int(input('Digite um número inteiro: '))
    soma=soma+n
    if n>maior:
        maior=n
    if n<menor and n<=maior:
        menor=n
media=soma/7
print(f'O maior númmero é {maior}, o menor é {menor} e a média dos números é:{media:.1f}')
