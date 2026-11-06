# Conta aberta — valores em reais (conciliação, acordo, salvamento)

Material de apoio das skills `recebimento-e-prestacao-de-contas-sinistro`, `proposta-de-acordo-sinistro` e `sinistro-patrimonial-automovel`. O script `scripts/calc_seguros_valores.py` (versão 0.1.1) faz estas contas; quando ele não roda, a conta é feita aqui, à mão, e a entrega diz: **"conta não conferida por script"**.

Regras de todas as contas:

- cada valor de entrada vem de um documento do caso, com página; valor sem documento **não vira R$ 0**: fica "não documentado" e a conta sai como fórmula;
- valor só em forma inequívoca (`50000`, `50.000`, `50.000,00`, `50000,00`). Sufixo `k`/`mil`/`milhões`, notação exponencial, sinal ou ponto decimal: pedir o valor de novo, sem normalizar;
- arredondamento ao centavo, metade para cima;
- toda conta tem contraprova por uma segunda operação;
- nenhum número aqui é promessa de pagamento, quitação ou reconhecimento de cobertura (Lei 15.040, art. 85, `context/lei-15040-2024.md:492`).

## 1. Conciliação do recebimento

| Termo | Fórmula | Fonte |
|---|---|---|
| recebido | soma dos créditos documentados | extrato ou comprovante (documento do caso) |
| diferença | reconhecido − recebido | aritmética |
| honorários | percentual contratual × base contratual (recebido ou reconhecido) | contrato de honorários |
| líquido aritmético | recebido − honorários − despesas autorizadas e documentadas | aritmética |

Diferença diferente de zero = divergência aberta: a quitação integral não sai; pede-se à seguradora o valor apurado de forma fundamentada (art. 87, § 6º, `context/lei-15040-2024.md:520`). Sem crédito documentado, recebido, diferença e líquido ficam em fórmula. Sem percentual, honorários e líquido ficam em fórmula. Despesa não informada não é deduzida, e isso não prova que não houve despesa.

| Passo | Operação | Valor | Documento |
|---|---|---|---|
| 1 | reconhecido | | |
| 2 | recebido = Σ créditos | | |
| 3 | diferença = (1) − (2) | | |
| 4 | honorários = % × base | | |
| 5 | líquido = (2) − (4) − despesas | | |
| 6 | contraprova: (4) + (5) + despesas = (2) | | |

**Caso resolvido à mão (fictício):** reconhecido R$ 50.000,00 (franquia já abatida); crédito de R$ 47.000,00; honorários de 10% sobre o efetivamente recebido; nenhuma despesa autorizada.
Diferença: 50.000,00 − 47.000,00 = **R$ 3.000,00** (contraprova 47.000,00 + 3.000,00 = 50.000,00). Honorários: 10% × 47.000,00 = **R$ 4.700,00**. Líquido aritmético: 47.000,00 − 4.700,00 = **R$ 42.300,00** (contraprova 4.700,00 + 42.300,00 = 47.000,00). Divergência aberta de R$ 3.000,00: sem quitação integral.

## 2. Comparação do acordo

| Termo | Fórmula |
|---|---|
| acima da oferta | contraproposta − oferta |
| abaixo do reclamado | reclamado − contraproposta |
| reclamado × oferta | reclamado − oferta = (acima da oferta) + (abaixo do reclamado) |
| faixa | mínimo ≤ contraproposta ≤ máximo (parâmetro interno; não vai à minuta) |

**Caso resolvido à mão (fictício):** reclamado R$ 55.000,00; oferta R$ 45.000,00; contraproposta R$ 48.000,00. Acima da oferta: **R$ 3.000,00**; abaixo do reclamado: **R$ 7.000,00**; contraprova: 45.000,00 + 3.000,00 + 7.000,00 = 55.000,00.

## 3. Reembolso de despesas de salvamento — duas hipóteses, sem escolher o regime

| Hipótese | Regra | Fonte |
|---|---|---|
| Lei 15.040 | despesas de contenção ou salvamento até o limite pactuado, sem reduzir a garantia | art. 67, caput (`context/lei-15040-2024.md:414`) |
| Lei 15.040 | sem limite diverso pactuado: 20% do limite máximo de indenização aplicável ao tipo de sinistro | art. 67, § 4º (`:422`) |
| Lei 15.040 | medidas expressamente recomendadas pela seguradora: totalidade, ainda que excedam o limite | art. 67, § 5º (`:424`) |
| Lei 15.040 | prevenção ordinária e medidas notoriamente inadequadas: fora do reembolso | art. 67, §§ 2º e 3º (`:418-420`) |
| Lei 15.040 | vale mesmo se o prejuízo não superar a franquia | art. 67, § 1º (`:416`) |
| Regime anterior | até o limite fixado no contrato (sem exceção para as recomendadas) | CC 771, par. ún., revogado (`context/cc-2002-original.md:308`) |
| Regime anterior (L4) | até os limites máximos de indenização; vigência não certificada | Circ. Susep 621, art. 39, I (`context/circular-susep-621-2021.md:336-339`) |

Fórmula na hipótese Lei 15.040: reembolso = recomendadas + mín(demais, limite). Quando há recomendadas **e** demais despesas, a lei não diz se as recomendadas consomem o limite das demais: mostrar as duas leituras (A: recomendadas fora do limite; B: recomendadas dentro do limite) e não escolher. Regime anterior sem limite pactuado: sem regra supletiva no corpus, fica em fórmula. Se as hipóteses dão valores diferentes, mostrar as duas lado a lado, sem dizer qual regime rege o caso.

**Caso resolvido à mão (fictício):** limite máximo de indenização R$ 100.000,00; limite de salvamento pactuado R$ 10.000,00; despesa de R$ 14.000,00 com medida expressamente recomendada pela seguradora.
Lei 15.040: recomendada, totalidade (§ 5º) = **R$ 14.000,00**. Regime anterior: mín(14.000,00; 10.000,00) = **R$ 10.000,00** pelo CC 771 par. ún.; pela Circ. 621 (L4), mín(14.000,00; 100.000,00) = R$ 14.000,00. As hipóteses divergem: o reembolso fica condicionado ao regime, sem escolher. Comparação: 14.000,00 − 10.000,00 = R$ 4.000,00 acima do limite pactuado; 20% × 100.000,00 = R$ 20.000,00 é só o limite supletivo do § 4º, que não se aplica porque há limite pactuado.

## 4. Campos do script

A lista completa dos campos de entrada e seus tipos está no dicionário `CAMPOS` do script e nos blocos ```campos``` das três skills. Exit 0 = calculado; 2 = entrada inválida (corrigir o dado e rodar de novo); 3 = fórmula aberta ou duas leituras (entregar a fórmula com `[VERIFICAR]`).
