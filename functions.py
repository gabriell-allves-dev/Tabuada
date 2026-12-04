green = '\033[1;32m'
red = '\033[1;31m'
import time

print(f'{green}')

def menu_inicial():
    print('='*6 + 'TABUADA' + '='*6)
    time.sleep(0.2)

    print()
    time.sleep(0.2)
    caixa()
    time.sleep(0.2)
    print('[1] - Iniciar')
    time.sleep(0.2)
    print('[2] - Sair')
    time.sleep(0.2)
    caixa()
    time.sleep(0.2)
    print()

    while True:
        try:
            caixa()
            time.sleep(0.2)
            opcao = int(input('Alternativa: '))
            time.sleep(0.2)
            caixa()
            time.sleep(0.2)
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
    print(f'{red}Valor inválido!{green}')
    time.sleep(1)
    print(f'\n{red}Insira um valor númerico{green}')
    caixa()
    print()

def tabuada():
    while True:
        while True:
            try:
                caixa()
                time.sleep(0.2)
                num = int(input('Digite um valor: '))
                time.sleep(0.2)
                caixa()
                break

            except ValueError:
                invalido_num()

        for n in range(1,11):
            time.sleep(0.2)
            print(f'{num} x {n} = {num*n}')

        print()
        time.sleep(0.2)
        caixa()
        time.sleep(0.2)
        print('[1] - Reiniciar operação')
        time.sleep(0.2)
        print('[2] - Sair')
        time.sleep(0.2)
        caixa()
        print()
        time.sleep(0.2)
        
        while True:
            
            try:
                caixa()
                time.sleep(0.2)
                opcao = int(input('Alternativa: '))
                time.sleep(0.2)
                caixa()
                time.sleep(0.2)
                print()
                break

            except ValueError:
                invalido_num()

        if opcao == 1:
            pass

        elif opcao == 2:
            break

def agradecimento():
    print()
    caixa()
    print('OBRIGADO POR USAR ESTE CÓDIGO!\n')
    time.sleep(1)
    caixa()
    print('ESTAMOS FINALIZANDO...\n')
    time.sleep(1)
    print(f'{red}FINALIZANDO...{green}\n')
    time.sleep(1.5)
    print(f'{red}FINALIZADO!{green}')
    caixa()
    time.sleep(0.5)