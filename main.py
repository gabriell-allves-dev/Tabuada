while True:
    try:
        num = int(input('Digite um valor: '))
        break

    except ValueError:
        print('Valor inválido')

for n in range(1,11):
    print(f'{num} x {n} = {num*n}')