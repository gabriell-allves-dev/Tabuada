from functions import menu_inicial, tabuada

opcao = menu_inicial()

if opcao == 1:
    tabuada()

elif opcao == 2:
    pass

else: 
    print('Valor inválido')