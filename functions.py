def menu_inicial():
    print('='*6 + 'TABUADA' + '='*6)

    print()
    caixa()
    print('[1] - Iniciar')
    print('[2] - Sair')
    caixa()
    print()

    while True:
        try:
            caixa()
            opcao = int(input('Alternativa: '))
            caixa()
            print()
            break

        except ValueError:
            invalido_num()
    return opcao

def caixa():
    print('='*20)

def invalido_num():
    print()
    caixa()
    print('Valor inválido!')
    print('\nInsira um valor númerico')
    caixa()
    print()

def tabuada():
    while True:
        while True:
            try:
                caixa()
                num = int(input('Digite um valor: '))
                caixa()
                break

            except ValueError:
                invalido_num()

        for n in range(1,11):
            print(f'{num} x {n} = {num*n}')

        print()
        caixa()
        print('[1] - Reiniciar operação')
        print('[2] - Sair')
        caixa()
        print()
        
        while True:
            
            try:
                caixa()
                opcao = int(input('Alternativa: '))
                caixa()
                print()
                break
            
            except ValueError:
                invalido_num()

        if opcao == 1:
            pass

        elif opcao == 2:
            break
