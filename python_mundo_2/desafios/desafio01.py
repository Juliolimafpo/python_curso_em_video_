valor_casa = float(input("Qual o valor da casa? R$ "))
salario = float(input("Valor do seu salario R$: "))
pagamento_anos = int(input("Quantos anos vai pagar? "))

meses = 12 * pagamento_anos

parcela = valor_casa / meses

if parcela > salario * (30 / 100):
    print("A parcela excedeu 30% do seu salario. Emprestimo negado!")
else:
    print(f"Emprestimo Aprovado. O valor da parcela é {parcela:.2f}")
