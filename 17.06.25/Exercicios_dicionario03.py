avaliacao={}
media=0
for i in range(3):
    aluno=str(input('Digite o nome do aluno: '))
    nota=float(input('Digite a nota do aluno:'))
    media+=nota
    avaliacao[aluno]=nota
for chave,valor in avaliacao.items():
    print(f'Aluno: {chave} - Nota: {valor}')
print(f'A média dos alunos é: {media/3:.2f}')
