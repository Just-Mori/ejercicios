n1 = int(input('Ingrese su primer numero '))
n2 = int(input('Ingrese su segundo numero '))

if n1 > n2:
    print(f'{n1} es el numero mayor')
elif n1 < n2:
    print(f'{n2} es el numero mayor')
else:
    print('ambos numeros son iguales')