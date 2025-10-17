#operações

import numeros

class Calculos:

    @staticmethod
    def somar():
        numerosInt = numeros.Calculadora.numeros()
        resultado = numerosInt[0] + numerosInt[1] 
        resultado = numeros.Inteiro.verificador(resultado)
        print(f"\nO resultado da operação {numerosInt[0]} + {numerosInt[1]} = {resultado}")
    
    @staticmethod
    def subtrair():
        numerosInt = numeros.Calculadora.numeros()
        resultado = numerosInt[0] - numerosInt[1] 
        resultado = numeros.Inteiro.verificador(resultado)
        print(f"\nO resultado da operação {numerosInt[0]} - {numerosInt[1]} = {resultado}")
    
    @staticmethod
    def multiplicar():
        numerosInt = numeros.Calculadora.numeros()
        resultado = numerosInt[0] * numerosInt[1] 
        print(f"\nO resultado da operação {numerosInt[0]} x {numerosInt[1]} = {resultado:.2f}")
    
    @staticmethod
    def divisao():
        numerosInt = numeros.Calculadora.numeros()
        if numerosInt[1] != 0:
            resultado = numerosInt[0] / numerosInt[1] 
            print(f"\nO resultado da operação {numerosInt[0]} / {numerosInt[1]} = {resultado:.2f}")
        else:
            print("\nErro, impossivel a divisão por 0.")