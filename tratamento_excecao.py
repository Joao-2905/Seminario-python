def dividir(dividendo, divisor):
    # Lança uma exceção quando o divisor é zero
    if divisor == 0:
        raise ValueError("O divisor não pode ser zero.")

    return dividendo / divisor


def main():
    try:
        numero1 = float(input("Digite o dividendo: "))
        numero2 = float(input("Digite o divisor: "))

        resultado = dividir(numero1, numero2)

    except ValueError as erro:
        # Captura valores inválidos e a exceção lançada com raise
        print("Erro:", erro)

    else:
        # Executado apenas quando não ocorre exceção
        print("Resultado:", resultado)

    finally:
        # Executado independentemente de ocorrer uma exceção
        print("Operação finalizada.")


if __name__ == "__main__":
    main()