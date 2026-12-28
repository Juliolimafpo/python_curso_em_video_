brasileirao = (
    "Flamengo",
    "Palmeiras",
    "Cruzeiro",
    "Bahia",
    "Botafogo",
    "Fluminense",
    "Mirassol",
    "São Paulo",
    "Atlético-MG",
    "Corinthians",
    "Grêmio",
    "Red Bull Bragantino",
    "Ceará",
    "Vasco",
    "Vitória",
    "Internacional",
    "Santos",
    "Fortaleza",
    "Juventude",
    "Sport",
)

print(15*'-=-')
print(f'Lista dos times do Brasileirão: {brasileirao}')
print(15*'-=-')
print(f'Os 5 primeiros são: {brasileirao[:5]}')
print(15*'-=-')
print(f'Os 4 ultimos são: {brasileirao[-4:]}')
print(15*'-=-')
print(f'Times em ordem alfabetica: {sorted(brasileirao)}')
print(15*'-=-')
print(f'O corinthians está na {brasileirao.index("Corinthians") + 1}º posição')
