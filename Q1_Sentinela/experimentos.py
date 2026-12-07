import os
from sentinela import executar

pasta = os.path.dirname(os.path.abspath(__file__))
configuracoes = [("A", 0.05), ("B", 0.01), ("C", 0.001)]

print(f"{'Config':<7}{'Taxa desejada':>14}{'Memória (MB)':>13}{'k':>3}{'Tempo hist. (s)':>16}{'Tempo cons. (s)':>16}"
      f"{'Dispensadas':>12}{'Verificações':>13}{'Falsos':>8}{'Taxa obs.':>10}")
for nome, taxa in configuracoes:
    r = executar(pasta, 2000000, taxa)
    print(f"{nome:<7}{taxa * 100:>13.1f}%{r['memoria_mb']:>13.2f}{r['k']:>3}{r['tempo_historico']:>16.2f}{r['tempo_consultas']:>16.2f}"
          f"{r['dispensadas']:>12}{r['verificacoes']:>13}{r['falsos']:>8}{r['taxa_observada']:>9.2f}%")