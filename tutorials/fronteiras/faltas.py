"""
Contagem de faltas seguidas: a regra atrás de uma fronteira.

Do lado de fora, só é preciso saber disto:

    quem_procurar(registros, limite=5)

O que entra: a lista de frequência, um registro por estudante, escola e dia letivo.
    {"estudante": "E01", "escola": "A", "dia": 1, "presente": False}

O que sai: quem está com `limite` ou mais faltas seguidas, da sequência mais longa
para a mais curta, em pares (estudante, faltas_seguidas).
    [("E03", 9), ("E02", 5)]

Todo o resto fica do lado de dentro: como juntar as duas escolas de quem mudou de
escola, o que fazer com um dia que chegou repetido, em que ordem contar. A tela, o
relatório e a mensagem não precisam saber de nada disso. As funções que começam
com _ são do lado de dentro.
"""

# O único lugar onde o número cinco aparece. Por que cinco, e não três, é uma
# decisão do time, não da programação.
LIMITE_PADRAO = 5


def quem_procurar(registros, limite=LIMITE_PADRAO):
    """Devolve quem está com `limite` ou mais faltas seguidas, da mais longa para a mais curta."""
    resultado = []
    for estudante, calendario in _calendario_por_pessoa(registros).items():
        seguidas = _faltas_seguidas_em_aberto(calendario)
        if seguidas >= limite:
            resultado.append((estudante, seguidas))
    # Da sequência mais longa para a mais curta. No empate, pelo código, para que a
    # mesma entrada dê sempre a mesma saída.
    resultado.sort(key=lambda par: (-par[1], par[0]))
    return resultado


def _calendario_por_pessoa(registros):
    """Monta um calendário por pessoa, não por matrícula.

    Quem muda de escola aparece nas duas listas com o mesmo código: os dias das
    duas entram no mesmo calendário. Um dia que chegou repetido conta uma vez só.
    Se em algum registro daquele dia a pessoa estava presente, conta presença.
    """
    calendarios = {}
    for registro in registros:
        calendario = calendarios.setdefault(registro["estudante"], {})
        dia = registro["dia"]
        calendario[dia] = calendario.get(dia, False) or registro["presente"]
    return calendarios


def _faltas_seguidas_em_aberto(calendario):
    """Conta as faltas do último dia registrado para trás, até a primeira presença.

    Quem voltou a frequentar zera a sequência: a lista é de quem está faltando agora.
    """
    seguidas = 0
    for dia in sorted(calendario, reverse=True):
        if calendario[dia]:
            break
        seguidas += 1
    return seguidas
