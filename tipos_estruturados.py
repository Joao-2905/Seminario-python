def main():
    # 1. Listas (list): mutáveis, ordenadas e sem tamanho fixo
    tecnologias = []
    tecnologias.append("VS Code")  # Adiciona um elemento à lista
    tecnologias.append("PyCharm")  # A lista cresce dinamicamente
    tecnologias.append("Jupyter")

    # 2. Dicionários (dict): estrutura de chave e valor
    criador = {
        "nome": "Guido van Rossum",
        "cargo": "Criador do Python",
        "ano_criacao": 1991
    }

    # 3. Tuplas (tuple): ordenadas e imutáveis
    coordenadas_instituto_cwi = (52.356, 4.953)

    # 4. Conjuntos (set): valores únicos e sem repetição
    conjunto_a = {1, 2, 3}
    conjunto_b = {3, 4, 5}

    # Operações entre conjuntos
    uniao = conjunto_a | conjunto_b           # {1, 2, 3, 4, 5}
    intersecao = conjunto_a & conjunto_b      # {3}

    # Exibição dos resultados
    print("Tecnologias:", tecnologias)
    print("Criador:", criador)
    print("Coordenadas do CWI:", coordenadas_instituto_cwi)
    print("União:", uniao)
    print("Interseção:", intersecao)


if __name__ == "__main__":
    main()