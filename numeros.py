#numeros

class Calculadora:
    @staticmethod
    def numeros():
        while True:
            try:
                numero1 = float(input("\nDigite o primeiro número: "))
                break
            except ValueError:
                print("\nErro. Digite apenas números.")
        while True:
            try:
                numero2 = float(input("Digite o segundo número: "))
                return numero1, numero2
            except ValueError:
                print("\nErro. Digite apenas números.")

class Inteiro:
    @staticmethod
    def verificador(nmr):
        if nmr % 1 == 0:
            nmr = int(nmr)
        return nmr