from datetime import date

ano_nasc = int(input("Ano de nascimento: "))
ano_atual = date.today().year
idade = ano_atual - ano_nasc

if idade < 18:
    anos_falta = 18 - idade
    print(
        f"Voce ainda vai se alistar no serviço militar, anos que faltam: {anos_falta}"
    )
    ano = anos_falta + ano_atual
    print(f"Seu alistamento será em {ano}")
elif idade == 18:
    print("Já está no momento de se alistar")
else:
    anos_passou = idade - 18
    print(f"Voce ja passou do prazo de se alistar, anos que passou: {anos_passou}")
    ano = ano_atual - anos_passou
    print(f"Seu alistamento foi em {ano}")
