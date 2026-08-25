lista_produtos = ['notebook', 'mouse', 'teclado', 'monitor']
print(f'Lista Inicial: {lista_produtos}')

#Alterando o primeiro elemento
lista_produtos[0] = 'PC Desktop'

print(lista_produtos)

#Adicionando um elemento na lista
lista_produtos.append('Webcam')

print(lista_produtos)

#Adicionando em uma posição
lista_produtos.insert(2, 'headset')
print(lista_produtos)

#Removendo um elemento pelo indice (posição) (usando o metodo pop)
lista_produtos.pop(1)
print(lista_produtos)

#Removendo um elemento pelo valor (usando o metodo remove)
lista_produtos.remove('teclado')
print(lista_produtos)

#Apagar o conteúdo da lista
# lista_produtos.clear()
# print(lista_produtos)

del lista_produtos #comando 'del' apaga a variável (nesse caso lista) da memória
print(lista_produtos)