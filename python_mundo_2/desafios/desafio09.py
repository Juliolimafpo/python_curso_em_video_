from time import sleep

valor_produto = float(input("Valor do produto: R$ "))

print(10 * "=-=")
print(" CONDIÇÕES DE PAGAMENTO")
print("[1] A vista 10% de desconto")
print("[2] No cartão a vista 5% de desconto")
print("[3] Em até 2x no cartão preço normal")
print("[4] 3x ou mais no cartão 20% de juros")
print(10 * "=-=")

resp = input("Opção: ").strip()
valor_final = 0
valido = True

print("Processando...")
sleep(1)

if resp == "1":
    valor_final = valor_produto - (valor_produto * (10 / 100))

elif resp == "2":
    valor_final = valor_produto - (valor_produto * (5 / 100))

elif resp == "3":
    valor_final = valor_produto
    parcela = valor_produto / 2
    print(f"Sua compra será parcelada em 2x de R${parcela:.2f}")
elif resp == "4":
    valor_final = valor_produto + (valor_produto * (20 / 100))
    total_parcelas = int(input("Quantas parcelas? "))
    parcela = valor_final / total_parcelas
    print(f"Sua compra será parcelada em {total_parcelas}x de R${parcela:.2f}")
else:
    valido = False
    print("Opção Invalida!")
if valido:
    print(f"O valor a ser pago será de {valor_final:.2f}")
