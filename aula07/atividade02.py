#ATIVIDADE PTD

MEDIA = 7.0

media_estudantes = []
provas = 4

for i in range (1):
    print(f'\nALUNO {i+1}')
    nota1 = float(input('Informe a nota do prova 1: '))
    nota2 = float(input('Informe a nota do prova 2: '))
    nota3 = float(input('Informe a nota do prova 3: '))
    nota4 = float(input('Informe a nota do prova 4: '))
    lista_medias = [nota1, nota2, nota3, nota4]
    media_aluno = sum(lista_medias) / len(lista_medias)
    
    print(f'Média do Aluno: {media_aluno}')
    

    

