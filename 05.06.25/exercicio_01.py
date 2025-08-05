letra=input('Aperte uma tecla (que exiba algo):').lower()
consoante=['q','r','t','y','p','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m','w']
vogal = ['a','e','i','o','u']
if letra in vogal:
    print(f'Você digitou {letra}, uma vogal!')
elif letra in consoante:
    print(f'Você digitou {letra}, uma consoante!') 
else:
    print(f'Você digitou {letra}, um símbolo ou número!')
