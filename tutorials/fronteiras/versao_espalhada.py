"""
A mesma tela, o mesmo relatório e a mesma mensagem, com a regra espalhada.

Aqui cada parte tem a sua cópia da contagem. Cada cópia fazia sentido quando foi
escrita. Depois a regra mudou num lugar e não nos outros:

- a tela conta por matrícula (estudante + escola), então quem mudou de escola
  some da lista;
- o relatório conta por pessoa, mas não trata dia repetido, então a lista que a
  escola mandou duas vezes vira falta em dobro;
- a mensagem copiou a tela.

As funções são curtas e legíveis. O problema não é o tamanho, é a localidade:
para trocar o limite de cinco faltas, é preciso lembrar de três lugares, e eles
já não concordam entre si.

Rode, de dentro desta pasta:  python3 versao_espalhada.py
e compare com:                 python3 versao_com_fronteira.py
"""

from dados_exemplo import FREQUENCIA


def montar_tela(registros):
    # Conta por matrícula: estudante + escola.
    por_matricula = {}
    for registro in registros:
        chave = (registro["estudante"], registro["escola"])
        por_matricula.setdefault(chave, {})[registro["dia"]] = registro["presente"]

    achados = []
    for (estudante, _escola), dias in por_matricula.items():
        seguidas = 0
        for dia in sorted(dias, reverse=True):
            if dias[dia]:
                break
            seguidas += 1
        if seguidas >= 5:
            achados.append((estudante, seguidas))
    achados.sort(key=lambda par: -par[1])

    linhas = ["Quem procurar (faltas seguidas):"]
    for estudante, seguidas in achados:
        linhas.append(f"  {estudante}  {seguidas}")
    return "\n".join(linhas)


def montar_relatorio(registros):
    # Conta por pessoa, mas guarda cada registro, inclusive os repetidos.
    por_pessoa = {}
    for registro in registros:
        por_pessoa.setdefault(registro["estudante"], []).append(
            (registro["dia"], registro["presente"])
        )

    total = 0
    for _estudante, dias in por_pessoa.items():
        seguidas = 0
        for _dia, presente in sorted(dias, reverse=True):
            if presente:
                break
            seguidas += 1
        if seguidas >= 5:
            total += 1
    return f"Relatório: {total} estudantes com 5 ou mais faltas seguidas."


def montar_mensagem(registros):
    # Copiado da tela.
    por_matricula = {}
    for registro in registros:
        chave = (registro["estudante"], registro["escola"])
        por_matricula.setdefault(chave, {})[registro["dia"]] = registro["presente"]

    codigos = []
    for (estudante, _escola), dias in por_matricula.items():
        seguidas = 0
        for dia in sorted(dias, reverse=True):
            if dias[dia]:
                break
            seguidas += 1
        if seguidas >= 5:
            codigos.append(estudante)

    if not codigos:
        return "Para a equipe: ninguém na lista desta semana."
    return (
        f"Para a equipe: {len(codigos)} estudantes na lista ({', '.join(codigos)}). "
        "A decisão de procurar cada família é de vocês."
    )


if __name__ == "__main__":
    print(montar_tela(FREQUENCIA))
    print()
    print(montar_relatorio(FREQUENCIA))
    print()
    print(montar_mensagem(FREQUENCIA))
