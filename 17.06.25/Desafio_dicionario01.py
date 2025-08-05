lista={}
while True:
    nome=str(input('Digite o nome ("FIM" para encerrar): ')).upper()
    if nome=='FIM':
        break
    telefone=str(input('Digite o número de telefone:  '))
    email=str(input('Digite o E-MAIL: ')).upper()
    lista[nome]=[telefone,email]
for nome,(telefone, email) in lista.items():
    print(f'Nome: {nome} | Número: {telefone} | E-MAIL: {email}')
    