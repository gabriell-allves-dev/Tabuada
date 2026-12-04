from functions import menu_inicial, tabuada, invalido_num, agradecimento

while True:
    opcao = menu_inicial()


    if opcao == 1:
        tabuada()

    elif opcao == 2:
        agradecimento()
        break

    else: 
        invalido_num()