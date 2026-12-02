def main():
    # Tipos de dados simples nativos
    idade = 21 # int (Inteiro)
    altura = 1.79 # float (Ponto Flutuante / Decimal)
    ativo = True # boll (Bolleano: True ou False)
    linguagem = "Python" # str (String / Texto)

    print("Informações cadastradas:")
    print(f"Idade: {idade} anos")
    print(f"Altura: {altura:.2f} m")
    print(f"Ativo: {ativo}")
    print(f"Linguagem: {linguagem}")

    print("\nTipos das variáveis:")
    print(f"idade: {type(idade).__name__}")
    print(f"altura: {type(altura).__name__}")
    print(f"ativo: {type(ativo).__name__}")
    print(f"linguagem: {type(linguagem).__name__}")


if __name__ == "__main__":
    main()