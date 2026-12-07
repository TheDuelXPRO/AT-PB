class UnionFind:
    def __init__(self, n):
        self.pai = list(range(n + 1))
        self.rank = [0] * (n + 1)
        self.grupos = n

    def find(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.find(self.pai[x])
        return self.pai[x]

    def union(self, a, b):
        raiz_a = self.find(a)
        raiz_b = self.find(b)
        if raiz_a == raiz_b:
            return False
        if self.rank[raiz_a] < self.rank[raiz_b]:
            self.pai[raiz_a] = raiz_b
        elif self.rank[raiz_a] > self.rank[raiz_b]:
            self.pai[raiz_b] = raiz_a
        else:
            self.pai[raiz_b] = raiz_a
            self.rank[raiz_a] += 1
        self.grupos -= 1
        return True

    def conectados(self, a, b):
        return self.find(a) == self.find(b)
