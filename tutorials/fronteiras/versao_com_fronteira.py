"""
Tela, relatório e mensagem usando a mesma fronteira.

Cada parte pede a lista a quem_procurar() e cuida só do seu pedaço: a tela mostra,
o relatório resume, a mensagem vira rascunho para a equipe. Nenhuma delas sabe
como a conta é feita. Para trocar o limite de cinco faltas, muda-se um lugar só,
em faltas.py.

Rode, de dentro desta pasta:  python3 versao_com_fronteira.py
"""

from dados_exemplo import FREQUENCIA
from faltas import LIMITE_PADRAO, quem_procurar


def montar_tela(registros):
    linhas = ["Quem procurar (faltas seguidas):"]
    for estudante, seguidas in quem_procurar(registros):
        linhas.append(f"  {estudante}  {seguidas}")
    return "\n".join(linhas)


def montar_relatorio(registros):
    total = len(quem_procurar(registros))
    return f"Relatório: {total} estudantes com {LIMITE_PADRAO} ou mais faltas seguidas."


def montar_mensagem(registros):
    """Rascunho para a equipe de campo. Nada é enviado sozinho."""
    lista = quem_procurar(registros)
    if not lista:
        return "Para a equipe: ninguém na lista desta semana."
    codigos = ", ".join(estudante for estudante, _ in lista)
    return (
        f"Para a equipe: {len(lista)} estudantes na lista ({codigos}). "
        "A decisão de procurar cada família é de vocês."
    )


if __name__ == "__main__":
    print(montar_tela(FREQUENCIA))
    print()
    print(montar_relatorio(FREQUENCIA))
    print()
    print(montar_mensagem(FREQUENCIA))
