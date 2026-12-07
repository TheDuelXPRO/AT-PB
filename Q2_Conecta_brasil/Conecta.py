import os
import sys
from UnionFind import UnionFind


def ler_rede(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        n, m = map(int, arquivo.readline().split())
        conexoes = []
        for linha in arquivo:
            if linha.strip() == "":
                continue
            a, b, custo = map(int, linha.split())
            if a == b:
                continue
            conexoes.append((custo, a, b))
    return n, m, conexoes


def kruskal(n, conexoes):
    uf = UnionFind(n)
    selecionadas = []
    historico = []
    for custo, a, b in sorted(conexoes):
        if uf.union(a, b):
            selecionadas.append((a, b, custo))
            historico.append((a, b, custo, uf.grupos))
            if len(selecionadas) == n - 1:
                break
    return selecionadas, historico, uf


def imprimir_relatorio(n, m, conexoes, selecionadas, uf):
    print("=== CONECTA BRASIL ===")
    print()
    print(f"Municípios analisados: {n}")
    print(f"Conexões disponíveis: {m}")
    print()
    print("Conexões selecionadas:")
    print()
    for a, b, custo in selecionadas:
        print(f"{a} - {b} | Custo: {custo}")
    print()
    print("----------------------------")
    print()
    custo_total = sum(custo for _, _, custo in selecionadas)
    print(f"Total de conexões: {len(selecionadas)}")
    print(f"Custo total: {custo_total}")
    print()
    if uf.grupos == 1:
        custo_todas = sum(custo for custo, _, _ in conexoes)
        economia = custo_todas - custo_total
        print(f"Custo de todas as conexões: {custo_todas}")
        print(f"Economia obtida: {economia}")
        print(f"Economia percentual: {economia / custo_todas * 100:.2f}".replace(".", ",") + "%")
        print()
        print("Situação: REDE COMPLETAMENTE CONECTADA")
    else:
        print("Situação: PROJETO INVIÁVEL")
        print(f"Grupos isolados: {uf.grupos}")


def salvar_historico(caminho, historico):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for a, b, custo, grupos in historico:
            arquivo.write(f"Conexão: {a} - {b}\nCusto: {custo}\nGrupos independentes restantes: {grupos}\n\n")


if __name__ == "__main__":
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho = sys.argv[1] if len(sys.argv) > 1 else os.path.join(pasta, "rede.txt")

    n, m, conexoes = ler_rede(caminho)
    selecionadas, historico, uf = kruskal(n, conexoes)

    imprimir_relatorio(n, m, conexoes, selecionadas, uf)
    salvar_historico(os.path.join(pasta, "historico.txt"), historico)