def main():
    # Lista com os salários dos funcionários
    salarios = [2500, 3200, 2800, 4500, 5100]

    # 1. Laço tradicional (for): percorre a lista passo a passo
    bonus_tradicional = []

    for valor in salarios:
        if valor > 3000:
            bonus_tradicional.append(valor * 1.10)

    # 2. List comprehension: forma reduzida e Pythonic
    bonus_pythonic = [
        valor * 1.10
        for valor in salarios
        if valor > 3000
    ]

    # Exibição dos resultados
    print("Salários originais:", salarios)
    print("Com bônus - for tradicional:", bonus_tradicional)
    print("Com bônus - list comprehension:", bonus_pythonic)


if __name__ == "__main__":
    main()