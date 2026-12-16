from datetime import date

ano_atual = date.today().year
maior = 0
menor = 0


for c in range(0, 7):
    
    ano_nasc = int(input("Ano de nascimento: "))

    if ano_atual - ano_nasc <18 :
        menor += 1
    else:
        maior += 1


print(f"Maiores de idade: {maior}")
print(f"Menores de idade: {menor}")
