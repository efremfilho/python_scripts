# Fronteira e localidade

Um exemplo pequeno para o capítulo 7 do guia [IA sem mágica](https://efrem.io/ia/pensamento-computacional/), sobre quem cuida de como o sistema vai mudar.

A regra é a do mini-PRD do capítulo: a lista de quem tem cinco ou mais faltas seguidas, da sequência mais longa para a mais curta, com códigos no lugar de nomes. Os dados são inventados.

## O que tem aqui

| Arquivo | O que mostra |
|---|---|
| `faltas.py` | A regra atrás de uma **fronteira**: uma entrada só, `quem_procurar(registros, limite=5)`, e o resto escondido lá dentro. É um **módulo profundo**: faz bastante coisa por trás de uma porta estreita. |
| `versao_com_fronteira.py` | Tela, relatório e mensagem pedindo a lista à mesma função. O limite de cinco faltas mora num lugar só. |
| `versao_espalhada.py` | As mesmas três partes, cada uma com a sua cópia da contagem. As funções são curtas e legíveis, e mesmo assim as três já não concordam. |
| `dados_exemplo.py` | Duas escolas, dez dias letivos, um estudante que muda de escola e uma lista enviada duas vezes. |
| `test_faltas.py` | Dez casos com resposta conhecida, conferidos só pela porta de entrada, mais um que confere os dados de exemplo. |

Não precisa instalar nada: é Python puro.

```bash
cd tutorials/fronteiras
python3 versao_com_fronteira.py   # tela, relatório e mensagem dizem 4
python3 versao_espalhada.py       # a tela mostra 3, o relatório diz 5
python3 -m unittest -v            # os testes
```

## As palavras

- **Fronteira**: o que entra, o que sai e o que fica escondido. A tela não precisa saber como a conta é feita, e a contagem não precisa saber de que cor é o botão.
- **Módulo profundo**: muita coisa por trás de uma entrada estreita. O contrário é o módulo raso, uma porção de peças finas, cada uma fazendo pouco. Pedaço pequeno não é a meta; fronteira clara é.
- **Localidade**: quando uma coisa muda, as mudanças ficam no mesmo lugar? Na versão com fronteira, trocar o limite é mexer numa linha de `faltas.py`. Na espalhada, são três lugares, e cada um já conta de um jeito.
- **Teste determinístico**: mesma entrada, mesma saída, sempre. Os testes não usam a data de hoje, sorteio, rede nem arquivo, e desempatam a ordem pelo código.

Os nomes "módulo profundo" e "localidade" aparecem na entrevista de Matt Pocock comentada no capítulo; a distinção entre módulo profundo e raso vem de John Ousterhout, em *A Philosophy of Software Design*.

## Para experimentar com um agente

Não é preciso ler cada linha. Dá para pedir à IA que explique, em linguagem natural, o que faz cada arquivo, e conferir pelo comportamento.

1. **Leia sem ler.** Peça: "Explique em português, sem jargão, o que `quem_procurar` recebe, o que devolve e o que decide lá dentro". Compare com a docstring do topo de `faltas.py`.
2. **Conte os lugares.** Peça ao agente para trocar o limite de cinco para três faltas nas duas versões. Quantos lugares mudaram em cada uma?
3. **Apague a luz do cômodo.** Peça para reescrever o miolo de `faltas.py` de outro jeito, sem mudar a entrada nem a saída, e rode `python3 -m unittest`. Se os testes passam sem mudar nada neles, a porta está bem guardada.
4. **Ache a divergência.** Rode as duas versões e peça ao agente que explique por que a espalhada dá 3 numa parte e 5 na outra. Quais estudantes entram e saem, e por quê?
5. **Decida a regra.** No dia em que alguém muda de escola, uma escola marca falta e a outra, presença. `faltas.py` conta presença. Quem deveria decidir isso, e onde essa decisão fica registrada?
