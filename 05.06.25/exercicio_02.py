frase=str(input('Digite uma frase e irei dizer quantas vogais tem nela: ')).lower()
n=0
for i in frase:
    if i in 'aeiou':
        n+=1
print(f'Sua frase possuí {n} vogais!')
