n=int(input('Quantas pessoas terão a temperatura analisada?')) #Recebe o número de pessoas
abaixo=0
normal=0
febril=0
febre=0
febreA=0
soma=0
abaixoM=0
normalM=0
febrilM=0
febreM=0
febreAM=0
for i in range(n):
    temp=float(input('Digite a temperatura em °C: '))
    if temp<35.5:
        print('Abaixo do normal - hipotermia ')
        abaixo+=1
        abaixoM+=temp #Soma das temps para média 
        soma+=temp
    elif temp>35.5 and temp<=37.2:
        print('Normal!')
        normal+=1
        normalM+=temp #Soma das temps para média 
        soma+=temp
    elif temp>37.2 and temp<=38:
        print('Estado febril')
        febril+=1
        febrilM+=temp #Soma das temps para média 
        soma+=temp
    elif temp>38 and temp<=39:
        print('Febre!')
        febre+=1
        febreM+=temp #Soma das temps para média 
        soma+=temp
    else:
        print('Febre alta!')
        febreA+=1
        febreAM+=temp #Soma das temps para média 
        soma+=temp
media=soma/n
print('Foi analisado:')
if abaixo!=0:
    print(f'{abaixo} pessoas com temperatura abaixo do normal com média de {abaixoM/ abaixo:.1f}°C')
if normal!=0:
    print(f'{normal} pessoas com temperatura normal com média de {normalM/normal:.1f}°C')
if febril!=0:
    print(f'{febril} pessoas em estado febril com média de {febrilM/febril:.1f}°C')
if febre!=0:
    print(f'{febre} pessoas com febre com média de {febreM/febre:.1f}°C')
if febreA!=0:
    print(f'{febreA} pessoas com febre alta com média de {febreAM/febreA:.1f}°C')
print(f'A média das temperaturas é {media:.1f}°C')
