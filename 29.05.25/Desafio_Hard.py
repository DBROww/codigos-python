print('Olá! Irei te auxiliar a monitorar seu consumo de água!')
altura=float(input('Qual é a altura do seu reservatório? (cm) '))
largura=float(input('Qual é a largura? (cm) '))
comprimento=float(input('Qual a medida do comprimento? (cm) '))
litros=altura*largura*comprimento/1000
print(f'Certo, seu reservatório tem uma capacidade de {litros} litros')
consumo=float(input('Em média, quanto equivale seu consumo de água em litros diário? '))
gasto=litros/consumo
decimal = gasto - int(gasto)

if gasto==2:
    print('Você deve economizar mais água, seu consumo está elevado rendendo apenas 2 dias.')
elif gasto<2:
    print('Vamos economizar mais água ai paizão? Situação ta crítica, seu reservatório não ta tankando 2 dias!')

elif (gasto>2) and (gasto<=7):
    # O item abaixo "gasto.is_integer()" eu pesquisei com a permissão do professor Tom para fazer a verificação se "gasto" é inteiro ou não.
    # Fora isso todo o código foi feito com base nos conhecimentos que adquiri durante as aulas!
    if gasto.is_integer():
        print(f'Seu consumo está sendo moderado, durando entre 2 e 7 dias, exatamente {int(gasto)} dias!')
    else:
        print(f'Seu consumo está sendo moderado, durando entre 2 e 7 dias, exatamente {int(gasto)} dias e {int(decimal*24)} horas!')
else:
    if gasto.is_integer():
        print(f'Seu consumo está ótimo, durando {int(gasto)} dias! Continue economizando água, você é top!')
    else:
        print(f'Seu consumo está ótimo, durando {int(gasto)} dias e {int(decimal*24)}! Continue economizando água, você é top!')
