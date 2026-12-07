import os
import sqlite3
import sys
import time
from BloomFilter import BloomFilter


def criar_banco(caminho_banco, caminho_historico):
    if os.path.exists(caminho_banco):
        os.remove(caminho_banco)
    conexao = sqlite3.connect(caminho_banco)
    conexao.execute("CREATE TABLE historico (identificador TEXT PRIMARY KEY)")   
    with open(caminho_historico, encoding="utf-8") as arquivo:
        lote = []
        for linha in arquivo:
            lote.append((linha.strip(),))
            if len(lote) == 50000:                       
                conexao.executemany("INSERT INTO historico VALUES (?)", lote)
                lote = []
        if lote:
            conexao.executemany("INSERT INTO historico VALUES (?)", lote)
    conexao.commit()
    return conexao


def carregar_filtro(caminho_historico, n_esperado, taxa_falsos):
    filtro = BloomFilter(n_esperado, taxa_falsos)
    with open(caminho_historico, encoding="utf-8") as arquivo:
        for linha in arquivo:                             
            filtro.inserir(linha.strip())
    return filtro


def verificar_definitivo(conexao, identificador):
    cursor = conexao.execute("SELECT 1 FROM historico WHERE identificador = ?", (identificador,))
    return cursor.fetchone() is not None


def processar_consultas(filtro, conexao, caminho_consultas, caminho_saida):
    total = dispensadas = verificacoes = falsos = 0
    with open(caminho_consultas, encoding="utf-8") as entrada, open(caminho_saida, "w", encoding="utf-8") as saida:
        for linha in entrada:
            identificador = linha.strip()
            if identificador == "":
                continue
            total += 1
            if filtro.consultar(identificador):           
                verificacoes += 1
                if verificar_definitivo(conexao, identificador):
                    resultado = "ENCONTRADO"
                else:
                    resultado = "NÃO_ENCONTRADO"
                    falsos += 1                           
                classificacao = "POSSIVELMENTE_CONHECIDO"
            else:                                         
                dispensadas += 1
                classificacao = "DEFINITIVAMENTE_DESCONHECIDO"
                resultado = "DISPENSADA"
            saida.write(f"{identificador}\nClassificação: {classificacao}\nVerificação definitiva: {resultado}\n\n")
    return total, dispensadas, verificacoes, falsos


def executar(pasta, n_esperado, taxa_falsos):
    caminho_historico = os.path.join(pasta, "historico.txt")
    caminho_consultas = os.path.join(pasta, "consultas.txt")

    inicio = time.perf_counter()
    filtro = carregar_filtro(caminho_historico, n_esperado, taxa_falsos)
    tempo_historico = time.perf_counter() - inicio

    conexao = criar_banco(os.path.join(pasta, "historico.db"), caminho_historico)

    inicio = time.perf_counter()
    total, dispensadas, verificacoes, falsos = processar_consultas(
        filtro, conexao, caminho_consultas, os.path.join(pasta, "saida.txt"))
    tempo_consultas = time.perf_counter() - inicio
    conexao.close()

    desconhecidos = dispensadas + falsos
    taxa_observada = falsos / desconhecidos * 100 if desconhecidos > 0 else 0
    return {
        "memoria_mb": filtro.memoria_bytes() / 1024 / 1024,
        "m": filtro.m,
        "k": filtro.k,
        "tempo_historico": tempo_historico,
        "tempo_consultas": tempo_consultas,
        "total": total,
        "dispensadas": dispensadas,
        "verificacoes": verificacoes,
        "falsos": falsos,
        "taxa_observada": taxa_observada,
    }


if __name__ == "__main__":
    pasta = os.path.dirname(os.path.abspath(__file__))
    n_esperado = int(sys.argv[1]) if len(sys.argv) > 1 else 2000000
    taxa_falsos = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01

    r = executar(pasta, n_esperado, taxa_falsos)

    print("=== OPERAÇÃO SENTINELA ===")
    print()
    print(f"Registros esperados: {n_esperado}")
    print(f"Taxa desejada de alarmes falsos: {taxa_falsos * 100:.2f}%".replace(".", ","))
    print(f"Tamanho do filtro: {r['m']} bits | Funções hash: {r['k']}")
    print(f"Memória do filtro: {r['memoria_mb']:.2f} MB".replace(".", ","))
    print()
    print(f"Tempo para processar o histórico: {r['tempo_historico']:.2f} s".replace(".", ","))
    print(f"Tempo para as consultas: {r['tempo_consultas']:.2f} s".replace(".", ","))
    print()
    print(f"Consultas processadas: {r['total']}")
    print(f"Dispensadas da verificação definitiva: {r['dispensadas']}")
    print(f"Verificações definitivas realizadas: {r['verificacoes']}")
    print(f"Alarmes falsos: {r['falsos']}")
    print(f"Taxa observada de alarmes falsos: {r['taxa_observada']:.2f}%".replace(".", ","))
    print()
    print("Resultado de cada consulta gravado em saida.txt")