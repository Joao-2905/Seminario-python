def main():
    # O tipo é definido em tempo de execução
    valor = 10
    print(valor, "-", type(valor).__name__)

    # A variável passa a referenciar um texto
    valor = "Python"
    print(valor, "-", type(valor).__name__)

    # A variável passa a referenciar uma lista
    valor = [1, 2, 3]
    print(valor, "-", type(valor).__name__)


if __name__ == "__main__":
    main()