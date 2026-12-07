import hashlib
import math


class BloomFilter:
    def __init__(self, n_esperado, taxa_falsos):
        self.m = math.ceil(-n_esperado * math.log(taxa_falsos) / (math.log(2) ** 2))
        self.k = max(1, round(self.m / n_esperado * math.log(2)))
        self.bits = bytearray(self.m)

    def _posicoes(self, identificador):
        resumo = hashlib.sha256(identificador.encode("utf-8")).digest()
        h1 = int.from_bytes(resumo[:8], "big")
        h2 = int.from_bytes(resumo[8:16], "big")
        posicoes = []
        for i in range(self.k):
            posicoes.append((h1 + i * h2) % self.m)
        return posicoes

    def inserir(self, identificador):
        for p in self._posicoes(identificador):
            self.bits[p] = 1

    def consultar(self, identificador):
        for p in self._posicoes(identificador):
            if self.bits[p] == 0:
                return False
        return True

    def memoria_bytes(self):
        return len(self.bits)