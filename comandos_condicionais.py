def main():
    # Exemplo de if, elif e else
    idade = int(input("Digite sua idade: "))

    # Verifica as condições em sequência
    if idade >= 18:
        print("Maior de idade")

    elif idade >= 16:
        print("Eleitor opcional")

    else:
        print("Menor de idade")


if __name__ == "__main__":
    main()