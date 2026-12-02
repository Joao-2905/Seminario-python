import asyncio
import time


async def baixar_arquivo(nome, tempo):
    # Simula o início de um download
    print("Iniciando:", nome)

    # Aguarda sem bloquear as outras tarefas
    await asyncio.sleep(tempo)

    print("Concluído:", nome)


async def main():
    inicio = time.perf_counter()

    # Executa os três downloads concorrentemente
    await asyncio.gather(baixar_arquivo("arquivo1.pdf", 3), baixar_arquivo("imagem.png", 2), baixar_arquivo("dados.csv", 1))
    
    fim = time.perf_counter()

    print("Tempo total:", round(fim - inicio, 2), "segundos")


if __name__ == "__main__":
    asyncio.run(main())