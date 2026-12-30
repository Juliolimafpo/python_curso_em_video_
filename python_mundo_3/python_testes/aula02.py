# num = [2,5,9,1]
# num[2] = 3
# num.append(7)
# num.sort(reverse=True)
# num.insert(2,2)
# if 5 in num:
#     num.remove(5) # procura da primeira ocorrencia
# else:
#     print('Nao achei o numero 4')
# print(num)
# print(f'Essa lista tem {len(num)} elementos')

# valores = []

# for cont in range(0,5):
#     valores.append(int(input(f'Digite o {cont}ª valor: '))) 

# for c, valor in enumerate(valores):
#     print(f'Na posição {c} encontrei o valor {valor}')

# print('Cheguei ao final da lista')

a = [2,3,4,7]
b = a[:] #Assim ele recebe uma copia de a dentro de b
b[2] = 8
print(f'Lista A: {a}')
print(f'Lista B: {b}')

#Muda as duas listas pq quando eu igualo o python cria uma ligação entre elas

