# Projeto de Bloco: Ciência da Computação – Assessment

Gabriel Rodrigues Consentino – Engenharia de Software – Instituto Infnet

Este repositório contém as duas questões do projeto final:

- **Questão 1 – Operação Sentinela:** pré-classificação de identificadores com filtro de Bloom e verificação definitiva em SQLite.
- **Questão 2 – Operação Conecta Brasil:** seleção das conexões de menor custo com o algoritmo de Kruskal e Union-Find.

O relatório técnico das duas questões está em `Gabriel_Rodrigues_PB_AT.pdf`.

## Requisitos

- Python 3 (testado com Python 3.14)
- Nenhuma biblioteca externa: são usados apenas módulos da biblioteca padrão (`hashlib`, `math`, `sqlite3`, `random`, `time`, `tracemalloc`, `unittest`).

## Estrutura

```
Q1_Sentinela/
    BloomFilter.py      estrutura do filtro de Bloom
    sentinela.py        programa principal
    gerar_dados.py      gera historico.txt e consultas.txt
    experimentos.py     executa as configurações de 5%, 1% e 0,1%
Q2_Conecta_brasil/
    UnionFind.py        estrutura de grupos (Union-Find)
    Conecta.py          programa principal (Kruskal)
    rede.txt            exemplo do enunciado
    gerar_dados.py      gera redes de teste
    experimentos.py     executa os cenários A, B e C
    test_conecta.py     testes automatizados
Gabriel_Rodrigues_PB_AT.pdf   relatório técnico
```

## Questão 1 – Operação Sentinela

Os arquivos de dados não estão no repositório por serem grandes. Gere-os antes de executar:

```bash
cd Q1_Sentinela
python3 gerar_dados.py                    # 2.000.000 no histórico e 500.000 consultas
```

Também é possível escolher as quantidades: `python3 gerar_dados.py 1000000 200000`.

Executar com uma configuração (quantidade esperada de registros e taxa desejada de alarmes falsos):

```bash
python3 sentinela.py 2000000 0.01
```

O relatório de execução aparece no terminal, e a classificação de cada consulta é gravada em `saida.txt`.

Para usar outros dados, substitua `historico.txt` e `consultas.txt` na pasta e informe a quantidade de registros do histórico no primeiro parâmetro.

Experimentos com as três taxas (5%, 1% e 0,1%):

```bash
python3 experimentos.py
```

## Questão 2 – Operação Conecta Brasil

Executar com o exemplo do enunciado (`rede.txt`):

```bash
cd Q2_Conecta_brasil
python3 Conecta.py
```

Executar com outro arquivo de entrada:

```bash
python3 Conecta.py outra_rede.txt
```

O resultado aparece no terminal, e a evolução dos grupos é gravada em `historico.txt`.

Gerar uma rede de teste (conectada ou desconectada):

```bash
python3 gerar_dados.py minha_rede.txt 1000 5000
python3 gerar_dados.py rede_desconectada.txt 20 40 desconectada
```

Experimentos com os cenários A (100), B (5.000) e C (50.000 municípios):

```bash
python3 experimentos.py
```

Testes automatizados:

```bash
python3 test_conecta.py -v
```
