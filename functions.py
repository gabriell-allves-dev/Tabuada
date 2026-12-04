def menu_inicial():
    print('='*6 + 'TABUADA' + '='*6)

    print('[1] - Iniciar')
    print('[2] - Sair')

    while True:
        try:
            opcao = int(input('Alternativa: '))
            break

        except ValueError:
            print('Valor inválido!')
            print('Digite uma alternativa do menu.')
    return opcao

def tabuada():
    while True:
        while True:
            try:
                num = int(input('Digite um valor: '))
                break

            except ValueError:
                print('Valor inválido!')
                print('Insira um valor númerico!')

        for n in range(1,11):
            print(f'{num} x {n} = {num*n}')

        print('[1] - Reiniciar operação')
        print('[2] - Sair')
        
        while True:
            
            try:
                opcao = int(input('Alternativa: '))
                break
            except ValueError:
                print('Valor inválido!')

        if opcao == 1:
            pass

        elif opcao == 2:
            break
