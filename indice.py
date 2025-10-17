#indice
class Localidade:
    @staticmethod
    def indice():
        while True:
            try:
                numero = int(input("\nDigite qual opção deseja ultilizar: "))
                return numero
            except ValueError:
                print("\nErro. Digite apenas números.")