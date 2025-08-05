nome=str(input('Salve! Por favor digite seu nome:')) 
idade=int(input('Certo, agora digite sua idade:'))
if idade >=70:
    print(f'Parabéns {nome}! Você tem direito a transporte público gratuito!')
else:
    print('Infelizmente você ainda não tem 70 anos e tem que pagar o transporte')