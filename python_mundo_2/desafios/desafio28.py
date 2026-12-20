n = int(input('Digite um numero: '))

A = 0
B = 1
c = 2

print(A, '->', B, end=' -> ')
while c < n:
    C = B + A
    A = B
    B = C
    print(C, end=' -> ')
    c += 1

print('FIM')