def ler_nota(numero):
    while True:
        try:
            entrada = input(f"Digite a {numero}ª nota: ")
            nota = float(entrada.replace(",", "."))

            if nota < 0 or nota > 10:
                raise ValueError

            return nota

        except ValueError:
            print("Digite uma nota numérica entre 0 e 10.")


def main():
    aluno = {
        "nome": input("Nome do estudante: "),
        "notas": []
    }

    # Realiza a leitura das três notas
    for numero in range(1, 4):
        aluno["notas"].append(ler_nota(numero))

    aluno["media"] = sum(aluno["notas"]) / len(aluno["notas"])

    if aluno["media"] >= 6:
        aluno["situacao"] = "Aprovado"
    else:
        aluno["situacao"] = "Reprovado"

    print("\nResultado")
    print("Estudante:", aluno["nome"])
    print(f"Média: {aluno['media']:.2f}")
    print("Situação:", aluno["situacao"])


if __name__ == "__main__":
    main()