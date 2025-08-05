while True:
    usuario=input('Digite seu nome de usuário: ')
    senha=input('Digite sua senha: ')
    if senha == usuario:
        print('Sua senha não pode ser a mesma que seu usuário! :( )')
    else:
        print('Sua conta foi cadastrada!')
        break
    