import time


def baixar_arquivo(nome, tempo):
    # Simula o início de um download
    print("Iniciando:", nome)

    # Bloqueia o programa durante o tempo informado
    time.sleep(tempo)

    print("Concluído:", nome)


def main():
    inicio = time.perf_counter()
    # Executa os downloads um após o outro
    baixar_arquivo("arquivo1.pdf", 3)
    baixar_arquivo("imagem.png", 2)
    baixar_arquivo("dados.csv", 1)

    fim = time.perf_counter()

    print("Tempo total:", round(fim - inicio, 2), "segundos")


if __name__ == "__main__":
    main()