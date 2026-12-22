print('------------------------------')
print('      LOJA SUPER BARATAO      ')
print('------------------------------')
total_conta = 0
maiorque1000 = 0
barato = ''
preco_barato = 0
c = 0
while True:
    nome_produto = input('Nome do produto: ').strip().capitalize()
    preço = float(input('Preço: R$'))



    resp = input('Quer continuar? [S/N] ').upper().strip()

    while resp != 'S' and resp != 'N':
        resp = input('Quer continuar? [S/N] ').upper().strip()

    total_conta += preço

    if preço > 1000:
        maiorque1000 += 1

    if c == 0:
        barato = nome_produto
        preco_barato = preço
    else:
        if preço < preco_barato:
            barato = nome_produto
            preco_barato = preço
    c += 1
    if resp == 'N':
        break

print('========================')
print('     FIM DO PROGRAMA    ')
print('========================')

print(f'O total da compra foi R${total_conta:.2f}')
print(f'Temos {maiorque1000} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {barato} que custa R${preco_barato:.2f}')