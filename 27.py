s = (int(input('digite um numero: ')),int(input('digite um numero: ')),int(input('digite um numero: ')),int(input('digite um numero: ')))
print(s)
print(f'o numero 9 apareceu {s.count(9)} vezes')
if 3 in s:
    print(f' o valor 3 apareceu na {s.index(3)+1} posicao')
else:
    print(' o numero 3 nao foi registrado.')
print('os numeros pares registrados foram: ')
for c in s:
    if (c% 2 == 0):
        print(c)





