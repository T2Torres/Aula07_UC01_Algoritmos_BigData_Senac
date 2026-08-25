META = 1000
META_MINIMA = 700

media_vendas = []
total_vendas = []

for i in range(10):
    print(f'\nVENDEDOR {i+1}')
    qtd = int(input('Quantidade de vendas: '))

    vendas = []
    for n in range(qtd):
        valor = float(input(f'Informe o valor {n+1}: '))
        vendas.append(valor)

    total = sum(vendas)
    media = total / len(vendas)

    total_vendas.append(total)
    media_vendas.append(media)


print('\nRESULTADOS')
for i, total in enumerate(total_vendas):
    print(f'\nVendedor {i+1}')
    print(f'Total das Vendas {total_vendas [i]}')
    print(f'Média das vendas {media_vendas [i]}')

    if total >= META:
        print('Meta alcançada')

    elif total >=META_MINIMA:
        print('Atingiu a meta mínima')
    
    else:
        print('Meta não alcançada')






# print(f'Total {total_vendas}')
# print(f'Media {media_vendas}')