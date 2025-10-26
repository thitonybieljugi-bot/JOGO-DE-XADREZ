import os
import zipfile

# Criar estrutura do projeto
project_dir = "movimentando-pecas-xadrez"
os.makedirs(os.path.join(project_dir, "tests"), exist_ok=True)

# Conteúdo dos arquivos
chess_moves = """# chess_moves.py
# Autor: thitonybieljugi-bot
# Desafio: Movimentando as Peças do Xadrez

class Peca:
    def __init__(self, cor):
        self.cor = cor

    def movimento_valido(self, origem, destino):
        raise NotImplementedError("Este método deve ser implementado nas subclasses.")


class Peao(Peca):
    def movimento_valido(self, origem, destino):
        x1, y1 = origem
        x2, y2 = destino
        direcao = 1 if self.cor == "branca" else -1
        return x1 == x2 and y2 - y1 == direcao


class Torre(Peca):
    def movimento_valido(self, origem, destino):
        x1, y1 = origem
        x2, y2 = destino
        return x1 == x2 or y1 == y2


class Bispo(Peca):
    def movimento_valido(self, origem, destino):
        x1, y1 = origem
        x2, y2 = destino
        return abs(x1 - x2) == abs(y1 - y2)


class Cavalo(Peca):
    def movimento_valido(self, origem, destino):
        x1, y1 = origem
        x2, y2 = destino
        dx, dy = abs(x1 - x2), abs(y1 - y2)
        return (dx, dy) in [(1, 2), (2, 1)]


class Rainha(Peca):
    def movimento_valido(self, origem, destino):
        return Torre.movimento_valido(self, origem, destino) or Bispo.movimento_valido(self, origem, destino)


class Rei(Peca):
    def movimento_valido(self, origem, destino):
        x1, y1 = origem
        x2, y2 = destino
        return abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1


if __name__ == "__main__":
    # Exemplo simples de uso
    rei = Rei("branca")
    print("Movimento do rei (4,4) -> (5,5):", rei.movimento_valido((4, 4), (5, 5)))
    print("Movimento do rei (4,4) -> (6,6):", rei.movimento_valido((4, 4), (6, 6)))"""

test_moves = """import unittest
from chess_moves import Peao, Torre, Bispo, Cavalo, Rainha, Rei

class TestMovimentosXadrez(unittest.TestCase):

    def test_peao(self):
        p = Peao("branca")
        self.assertTrue(p.movimento_valido((1, 1), (1, 2)))
        self.assertFalse(p.movimento_valido((1, 1), (1, 3)))

    def test_torre(self):
        t = Torre("preta")
        self.assertTrue(t.movimento_valido((0, 0), (0, 7)))
        self.assertFalse(t.movimento_valido((0, 0), (1, 1)))

    def test_bispo(self):
        b = Bispo("branca")
        self.assertTrue(b.movimento_valido((2, 0), (5, 3)))
        self.assertFalse(b.movimento_valido((2, 0), (5, 4)))

    def test_cavalo(self):
        c = Cavalo("preta")
        self.assertTrue(c.movimento_valido((4, 4), (5, 6)))
        self.assertFalse(c.movimento_valido((4, 4), (6, 6)))

    def test_rainha(self):
        q = Rainha("branca")
        self.assertTrue(q.movimento_valido((1, 1), (1, 5)))
        self.assertTrue(q.movimento_valido((1, 1), (4, 4)))
        self.assertFalse(q.movimento_valido((1, 1), (2, 3)))

    def test_rei(self):
        k = Rei("preta")
        self.assertTrue(k.movimento_valido((4, 4), (5, 5)))
        self.assertFalse(k.movimento_valido((4, 4), (6, 6)))


if __name__ == "__main__":
    unittest.main()
"""

readme = """# ♟️ Desafio: Movimentando as Peças do Xadrez

Projeto desenvolvido em **Python** que simula os movimentos básicos das peças do xadrez, conforme as regras oficiais.

## 🚀 Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/thitonybieljugi-bot/movimentando-pecas-xadrez.git
   cd movimentando-pecas-xadrez
