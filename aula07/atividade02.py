#ATIVIDADE PTD

MEDIA = 7.0

media_estudantes = []


for i in range (2):
    print(f'\nALUNO {i+1}')
    nota1 = float(input('Informe a nota do prova 1: '))
    nota2 = float(input('Informe a nota do prova 2: '))
    nota3 = float(input('Informe a nota do prova 3: '))
    nota4 = float(input('Informe a nota do prova 4: '))
    lista_medias = [nota1, nota2, nota3, nota4]
    media_aluno = sum(lista_medias) / len(lista_medias)
    media_estudantes.append(media_aluno)
    
    # print(f'Média do Aluno: {media_aluno}')
    # if media_aluno >= MEDIA:
    #     print('Aluno aprovado')

    # else:
    #     print('Aluno reprovado')



print('\nMédia dos alunos')
for i, media_aluno in enumerate(media_estudantes):
    print(f'\nAluno {i+1}')
    print(f'Média: {media_aluno}')
    if media_aluno >= MEDIA:
        print('Aprovado')
   
    else:
        print('Reprovado')

         
   