class Conta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    # Define como o objeto será apresentado
    def __str__(self):
        return f"Conta de {self.titular}: R$ {self.saldo:.2f}"

    # Permite somar duas contas com o operador +
    def __add__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented

        novo_titular = f"{self.titular} e {outra.titular}"
        novo_saldo = self.saldo + outra.saldo

        return Conta(novo_titular, novo_saldo)


def main():
    conta1 = Conta("Fábio", 500)
    conta2 = Conta("João", 350)

    conta_grupo = conta1 + conta2

    print(conta1)
    print(conta2)
    print("Soma:", conta_grupo)


if __name__ == "__main__":
    main()