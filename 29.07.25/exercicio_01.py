#Criando pasta
pasta='PYTHON\\29.07.25\\nomes.txt'
#pedindo nomes e adicionando a lista
for i in range(3):
    nomes=str(input('Digite três nomes:'))
    with open( pasta, "a") as arquivo:
        arquivo.write(f'{i+1}:{nomes}\n') 
print('Os nomes foram arquivados.')
