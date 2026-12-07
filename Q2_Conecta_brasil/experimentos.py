import os
import time
import tracemalloc
from gerar_dados import gerar_rede
from Conecta import ler_rede, kruskal

cenarios = [
    ("A - Pequena rede", 100, 500),
    ("B - Rede regional", 5000, 25000),
    ("C - Rede nacional", 50000, 250000),
]

pasta = os.path.dirname(os.path.abspath(__file__))

print(f"{'Cenário':<20} {'Tempo (s)':>10} {'Memória (MB)':>13} {'Selecionadas':>13} {'Custo final':>12} {'Descartadas':>12}")
for nome, n, m in cenarios:
    caminho = os.path.join(pasta, f"rede_{n}.txt")
    gerar_rede(caminho, n, m)

    tracemalloc.start()
    inicio = time.perf_counter()
    n_lido, m_lido, conexoes = ler_rede(caminho)
    selecionadas, historico, uf = kruskal(n_lido, conexoes)
    tempo = time.perf_counter() - inicio
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    custo = sum(c for _, _, c in selecionadas)
    descartadas = m_lido - len(selecionadas)
    print(f"{nome:<20} {tempo:>10.3f} {pico / 1024 / 1024:>13.2f} {len(selecionadas):>13} {custo:>12} {descartadas:>12}")