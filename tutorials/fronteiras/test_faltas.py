"""
Dez casos com resposta conhecida, conferidos só pela porta de entrada.

Os testes chamam quem_procurar() e mais nada: não olham as funções de dentro (as
que começam com _). Por isso dá para reescrever o miolo de faltas.py inteiro sem
mudar uma linha aqui. Os dados são inventados e ficam no próprio teste. Não há
data de hoje, sorteio, rede nem arquivo: rodou duas vezes, dá o mesmo resultado.

Rode, de dentro desta pasta:  python3 -m unittest -v
"""

import unittest

from dados_exemplo import FREQUENCIA, frequencia
from faltas import quem_procurar


class QuemProcurar(unittest.TestCase):

    def test_01_cinco_faltas_seguidas_entra(self):
        registros = frequencia("E01", "A", "PPPPPFFFFF")
        self.assertEqual(quem_procurar(registros), [("E01", 5)])

    def test_02_quatro_faltas_seguidas_nao_entra(self):
        registros = frequencia("E01", "A", "PPPPPPFFFF")
        self.assertEqual(quem_procurar(registros), [])

    def test_03_presenca_no_meio_quebra_a_sequencia(self):
        registros = frequencia("E01", "A", "FFFPFFFF")  # três, presença, quatro
        self.assertEqual(quem_procurar(registros), [])

    def test_04_quem_voltou_sai_da_lista(self):
        registros = frequencia("E01", "A", "FFFFFFFP")
        self.assertEqual(quem_procurar(registros), [])

    def test_05_mudanca_de_escola_conta_a_pessoa_e_nao_a_matricula(self):
        registros = (
            frequencia("E01", "A", "PPFFF")
            + frequencia("E01", "B", "FF", primeiro_dia=6)
        )
        self.assertEqual(quem_procurar(registros), [("E01", 5)])

    def test_06_dia_repetido_conta_uma_vez(self):
        lista = frequencia("E01", "A", "PPPPPPFFFF")
        reenvio = [registro for registro in lista if registro["dia"] == 10]
        self.assertEqual(quem_procurar(lista + reenvio), [])

    def test_07_presenca_em_qualquer_registro_do_dia_vale_presenca(self):
        # No dia da mudança, a escola antiga marcou falta e a nova, presença.
        registros = (
            frequencia("E01", "A", "FFFFF")
            + frequencia("E01", "B", "PFFFF", primeiro_dia=5)
        )
        self.assertEqual(quem_procurar(registros), [])

    def test_08_a_ordem_de_chegada_nao_muda_o_resultado(self):
        registros = frequencia("E01", "A", "PFFFFFF") + frequencia("E02", "A", "PPFFFFF")
        esperado = [("E01", 6), ("E02", 5)]
        self.assertEqual(quem_procurar(registros), esperado)
        self.assertEqual(quem_procurar(list(reversed(registros))), esperado)

    def test_09_mais_longa_primeiro_e_empate_pelo_codigo(self):
        registros = (
            frequencia("E09", "A", "FFFFF")
            + frequencia("E02", "A", "FFFFFFF")
            + frequencia("E05", "A", "FFFFF")
        )
        self.assertEqual(quem_procurar(registros), [("E02", 7), ("E05", 5), ("E09", 5)])

    def test_10_o_limite_muda_num_lugar_so(self):
        registros = frequencia("E01", "A", "PPPPPPPFFF")
        self.assertEqual(quem_procurar(registros), [])
        self.assertEqual(quem_procurar(registros, limite=3), [("E01", 3)])


class DadosDeExemplo(unittest.TestCase):

    def test_a_lista_dos_dados_de_exemplo(self):
        # E05 mudou de escola; a escola B mandou os dias 9 e 10 duas vezes.
        self.assertEqual(
            quem_procurar(FREQUENCIA),
            [("E03", 9), ("E05", 6), ("E07", 6), ("E02", 5)],
        )


if __name__ == "__main__":
    unittest.main()
