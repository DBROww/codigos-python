M=0 #Soma da idade dos homens
F=0 #Soma da idade das mulheres 
quantM=0 #Quantidade de homens
quantF=0 #Quantidade de mulheres
for i in range(5): #Pedir os dados 5 vezes 
    idade=int(input('Digite a idade da pessoa: '))
    sexo=str(input('Digite o sexo da pessoa M/F:  ')).upper()
    if sexo=='M':
        quantM+=1
        M+=idade
    else:
        quantF+=1
        F+=idade
if M==0: 
    idadeM=M
    idadeF=F/quantF #Média idade F
    idadeG=(M+F)/5 #Média idade total
elif F==0:
    idadeM=M/quantM #Média idade M
    idadeF=F #Média idade F
    idadeG=(M+F)/5 #Média idade total
else:
    idadeM=M/quantM #Média idade M
    idadeF=F/quantF #Média idade F
    idadeG=(M+F)/5 #Média idade total
print(f'A idade média das mulheres é {int(idadeF)}')
print(f'A idade média dos homens é {int(idadeM)}')
print(f'A idade média do grupo é {int(idadeG)}')
