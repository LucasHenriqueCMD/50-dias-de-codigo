entrada = input("Digite números separados por espaço: ")

if not entrada.strip():
    print("Erro: lista vazia.")
else:
    try:
        numeros = list(map(int, entrada.split()))

        print("\nResultados:")
        print(f"Soma: {sum(numeros)}")
        print(f"Média: {sum(numeros) / len(numeros)}")
        print(f"Maior número: {max(numeros)}")
        print(f"Menor número: {min(numeros)}")

    except ValueError:
        print("Erro: digite apenas números.")