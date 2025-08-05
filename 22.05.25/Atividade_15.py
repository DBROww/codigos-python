nome=str(input('Digite seu nome:'))
idade=int(input(f'Olá {nome}! Por favor digite sua idade: '))
if idade>=18:
    CNH=str(input(f'{nome}, você possui CNH? s/n: '))
    if CNH=='s' or CNH=='S':
         car=str(input('Você possui algum veículo? s/n: '))
         if car=='s' or car=='S':
            print('Você pode dirigir!')
         else:
            print('Você precisa obter um veículo.')
    else:
        print('Você precisa tirar habilitação primeiro.')
else: 
     print('Você ainda não tem idade pra ter o toque pae!')
