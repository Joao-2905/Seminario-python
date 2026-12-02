class Conta:
    def __init__(self, saldo):
        # Inicializa o objeto com um saldo
        self.saldo = saldo

    def __str__(self):
        # Define a representação textual do objeto
        return f"Conta com saldo: R$ {self.saldo:.2f}"

    def __add__(self, outra):
        # Define o comportamento do operador +
        if not isinstance(outra, Conta):
            return NotImplemented

        return Conta(self.saldo + outra.saldo)


def main():
    # Criação dos objetos
    conta1 = Conta(100)
    conta2 = Conta(200)

    # O operador + chama automaticamente __add__
    conta3 = conta1 + conta2

    # A função print chama automaticamente __str__
    print(conta3)


if __name__ == "__main__":
    main()
    