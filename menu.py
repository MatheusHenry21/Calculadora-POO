#menu

from os import system
system('cls')

import operacoes, indice

class Menu:

    def menu():

        acao = operacoes.Calculos()

        while True:
            print("\n --- MENU ---")
            print("1 - Adição")
            print("2 - Subtração")
            print("3 - Multiplicação")
            print("4 - Divisão")
            print("5 - Sair")

            opcao = indice.Localidade.indice()

            if opcao == 5:
                print("\nSaindo... até logo!")
                break

            elif opcao == 1:
                acao.somar()

            elif opcao == 2:
                acao.subtrair()

            elif opcao == 3:
                acao.multiplicar()

            elif opcao == 4:
                acao.divisao()
            
            else:
                print("\nNão existe esse indice! Tente novamente.")

    menu()