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