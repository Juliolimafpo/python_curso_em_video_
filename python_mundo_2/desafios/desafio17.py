numero_primo = int(input("Digite um numero inteiro: "))
primo = True
for c in range(2, numero_primo):
    if numero_primo % c == 0:
        primo = False

if numero_primo >= 2 and primo:

    print(f"{numero_primo} é um numero primo")

else:
    print("Não é numero primo")
