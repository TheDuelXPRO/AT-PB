import os
import tempfile
import unittest
from Conecta import ler_rede, kruskal


def rodar(texto):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as arquivo:
        arquivo.write(texto)
        caminho = arquivo.name
    n, m, conexoes = ler_rede(caminho)
    os.remove(caminho)
    selecionadas, historico, uf = kruskal(n, conexoes)
    custo = sum(c for _, _, c in selecionadas)
    return selecionadas, historico, uf, custo


class TesteConectaBrasil(unittest.TestCase):

    def test_rede_pequena(self):
        texto = "7 11\n1 2 8\n1 3 5\n2 3 9\n2 4 11\n3 4 7\n3 5 12\n4 5 6\n4 6 10\n5 6 4\n5 7 13\n6 7 3\n"
        selecionadas, historico, uf, custo = rodar(texto)
        self.assertEqual(custo, 33)
        self.assertEqual(len(selecionadas), 6)
        self.assertEqual(uf.grupos, 1)
        self.assertEqual(historico[-1][3], 1)

    def test_rede_desconectada(self):
        texto = "5 2\n1 2 4\n3 4 2\n"
        selecionadas, historico, uf, custo = rodar(texto)
        self.assertEqual(uf.grupos, 3)
        self.assertFalse(uf.conectados(1, 3))
        self.assertTrue(uf.conectados(1, 2))

    def test_conexoes_de_mesmo_custo(self):
        texto = "4 6\n1 2 5\n2 3 5\n3 4 5\n4 1 5\n1 3 5\n2 4 5\n"
        selecionadas, historico, uf, custo = rodar(texto)
        self.assertEqual(len(selecionadas), 3)
        self.assertEqual(custo, 15)
        self.assertEqual(uf.grupos, 1)

    def test_laco_e_conexao_duplicada(self):
        texto = "3 4\n1 1 1\n1 2 9\n1 2 2\n2 3 4\n"
        selecionadas, historico, uf, custo = rodar(texto)
        self.assertEqual(custo, 6)
        self.assertNotIn((1, 1, 1), selecionadas)


if __name__ == "__main__":
    unittest.main()