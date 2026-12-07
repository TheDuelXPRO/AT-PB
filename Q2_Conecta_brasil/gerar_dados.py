import random
import sys


def gerar_rede(caminho, n, m, conectada=True, semente=42):
    random.seed(semente)
    conexoes = []
    if conectada:
        ordem = list(range(1, n + 1))
        random.shuffle(ordem)
        for i in range(n - 1):
            conexoes.append((ordem[i], ordem[i + 1], random.randint(1, 1000)))
        limite = n
    else:
        limite = n // 2
    while len(conexoes) < m:
        a = random.randint(1, limite)
        b = random.randint(1, limite)
        if a != b:
            conexoes.append((a, b, random.randint(1, 1000)))
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"{n} {m}\n")
        for a, b, custo in conexoes:
            arquivo.write(f"{a} {b} {custo}\n")


if __name__ == "__main__":
    caminho = sys.argv[1]
    n = int(sys.argv[2])
    m = int(sys.argv[3])
    conectada = not (len(sys.argv) > 4 and sys.argv[4] == "desconectada")
    gerar_rede(caminho, n, m, conectada)
    print(f"Arquivo {caminho} gerado com {n} municípios e {m} conexões")