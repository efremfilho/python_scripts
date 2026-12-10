"""
Frequência inventada de duas escolas, em dez dias letivos.

Códigos no lugar de nomes. Em cada linha, P é presença e F é falta, na ordem dos dias.
"""


def frequencia(estudante, escola, padrao, primeiro_dia=1):
    """Transforma "PPFF" em registros, um por dia letivo, a partir de `primeiro_dia`."""
    return [
        {"estudante": estudante, "escola": escola, "dia": primeiro_dia + i, "presente": letra == "P"}
        for i, letra in enumerate(padrao)
    ]


ESCOLA_A = (
    frequencia("E01", "A", "PPPPPPPPPP")      # veio todos os dias
    + frequencia("E02", "A", "PPPPPFFFFF")    # cinco faltas seguidas, em aberto
    + frequencia("E03", "A", "PFFFFFFFFF")    # nove
    + frequencia("E04", "A", "FFFFFFPPPP")    # faltou seis dias, mas voltou
    + frequencia("E05", "A", "PPPPFF")        # muda para a escola B no dia 7
)

ESCOLA_B = (
    frequencia("E05", "B", "FFFF", primeiro_dia=7)  # a mesma pessoa, com nova matrícula
    + frequencia("E06", "B", "PPPPPPFFFF")          # quatro
    + frequencia("E07", "B", "PPPPFFFFFF")          # seis
)

# A escola B mandou a lista dos dias 9 e 10 duas vezes.
REENVIO_B = [registro for registro in ESCOLA_B if registro["dia"] in (9, 10)]

FREQUENCIA = ESCOLA_A + ESCOLA_B + REENVIO_B
