import os
import random
import sys


def gerar_dados(pasta, n_historico=2000000, n_consultas=500000, semente=42):
    random.seed(semente)
    n_desconhecidos = n_consultas // 2
    usados = set()
    identificadores = []
    while len(identificadores) < n_historico + n_desconhecidos:
        ident = f"USR-{random.getrandbits(32):08X}"       
        if ident not in usados:
            usados.add(ident)
            identificadores.append(ident)
    historico = identificadores[:n_historico]
    desconhecidos = identificadores[n_historico:]
    conhecidos = random.sample(historico, n_consultas - n_desconhecidos)
    consultas = conhecidos + desconhecidos
    random.shuffle(consultas)

    with open(os.path.join(pasta, "historico.txt"), "w", encoding="utf-8") as arquivo:
        for ident in historico:
            arquivo.write(ident + "\n")
    with open(os.path.join(pasta, "consultas.txt"), "w", encoding="utf-8") as arquivo:
        for ident in consultas:
            arquivo.write(ident + "\n")


if __name__ == "__main__":
    pasta = os.path.dirname(os.path.abspath(__file__))
    n_historico = int(sys.argv[1]) if len(sys.argv) > 1 else 2000000
    n_consultas = int(sys.argv[2]) if len(sys.argv) > 2 else 500000
    gerar_dados(pasta, n_historico, n_consultas)
    print(f"Gerados historico.txt ({n_historico}) e consultas.txt ({n_consultas})")