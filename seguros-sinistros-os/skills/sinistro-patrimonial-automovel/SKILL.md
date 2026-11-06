---
name: sinistro-patrimonial-automovel
description: "Particularidades do sinistro de danos e de automóvel para o segurado: limite e valor do interesse, rateio, franquia, indenização integral, reparo e peças, transferência do veículo e sub-rogação, com fonte local; ramos de danos fora do recorte ficam PENDENTE DE FONTE."
---

# Sinistro patrimonial e de automóvel

**Guidance only.** Organiza prova, valores e argumentos do ramo; perícia e regulação técnicas são da seguradora e de peritos — o plugin não emite laudo nem valor de mercado.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Apólice e condições do ramo (modalidade de casco, LMI, franquias, rede referenciada), descrição do evento, boletim e laudos, fotos, orçamentos e notas, documentos do bem/veículo, eventual alienação fiduciária, transferência do bem, comunicações da seguradora.

## 2. Regras de danos (Lei 15.040, hipótese de regência)

| Tema | Regra | Localizador |
|---|---|---|
| Teto | garantia e indenização não superam o valor do interesse; indenização não excede a garantia | `context/lei-15040-2024.md:532`, `:534` |
| Rateio por infrasseguro | não há rateio em sinistro parcial **salvo disposição em contrário**; se pactuado, a apólice exemplifica a fórmula | `context/lei-15040-2024.md:536-540` |
| Seguro a valor de novo | lícito; sem cláusula de rateio | `context/lei-15040-2024.md:542-546` |
| Vício oculto | não presumido na garantia | `context/lei-15040-2024.md:548-552` |
| Sub-rogação | seguradora sub-roga-se no que pagar; ato do segurado que a reduza é ineficaz; não pode prejudicar direito remanescente do segurado | `context/lei-15040-2024.md:554-560`; exceções por culpa não grave de familiares/empregados `context/lei-15040-2024.md:562-568` |
| Despesas de salvamento | reembolso até o limite pactuado; 20% do limite máximo se nada pactuado; mesmo abaixo da franquia | `context/lei-15040-2024.md:414-422` |
| Transferência do interesse (ex.: venda do veículo) | implica cessão do seguro (art. 108 caput), **salvo** se o cessionário exercer atividade que aumente relevantemente o risco ou não preencher os requisitos da técnica de seguro — aí a cessão depende de **anuência prévia** da seguradora, não é automática (§ 1º); ineficaz se não comunicada em 30 dias (art. 109); seguradora pode resolver em 15 dias (§ 1º); seguro obrigatório: cessão independe de comunicação (art. 110) | `context/lei-15040-2024.md:620-636` |
| Suspensões de prazo | em **veículos automotores**, a manifestação sobre cobertura e o pagamento só podem ser suspensos **1 vez** | `context/lei-15040-2024.md:502`, `context/lei-15040-2024.md:516` |

Transferência sem comunicação: a Súmula 465 (Ressalvada a hipótese de efetivo agravamento do risco, a seguradora não se exime do dever de indenizar em razão da transferência do veículo sem a sua prévia comunicação — `context/stj-sumulas-ramos.md:729-735`) convive com os arts. 13–16 e 108–109 da lei — tensão **T3**, 🟡; apresentar os dois argumentos, sem conclusão.

## 3. Automóvel — regulação infralegal (Circ. Susep 639/2021; vigência não certificada, L4)

| Tema | Regra | Localizador |
|---|---|---|
| Modalidades de casco | valor de mercado referenciado (tabela + fator de ajuste na data do sinistro) ou valor determinado | `context/circular-susep-639-2021.md:63-77` |
| Tabela substituta | cláusula deve prever tabela substituta | `context/circular-susep-639-2021.md:87-90` |
| Franquia por item | única ou por item, conforme as condições | `context/circular-susep-639-2021.md:113-116` |
| Indenização integral | critérios nas condições; **vedada a dedução de avarias previamente constatadas** | `context/circular-susep-639-2021.md:120-123` |
| Zero quilômetro | tratamento definido nas condições | `context/circular-susep-639-2021.md:124-127` |
| Reparo | livre escolha ou rede referenciada, com aviso de perda de garantia fora da rede da montadora; acesso ao orçamento com relação das peças | `context/circular-susep-639-2021.md:131-163` |
| Alienação fiduciária | forma de pagamento da indenização integral nas condições | `context/circular-susep-639-2021.md:171-172` |

Para danos em geral, regime infralegal anterior: Circ. 621 arts. 41–47 (`context/circular-susep-621-2021.md:361-395`), L4. Res. CNSP 496 vale para danos formados/renovados a partir de 05/01/2027 (`context/cnsp-496-2026-dou.md:441`).

## 4. Roteiro do caso

1. Mapear a cobertura acionada com `mapa-cobertura-apolice` (cláusula + página).
2. Valor: LMI/modalidade, franquia aplicável, eventual rateio **só se pactuado**, salvados — cada número com documento; sem tabela/orçamento ⇒ `PENDENTE DE PROVA`.
3. Prazos: tabela condicional de `pedidos-complementares-regulacao` (lembrando a suspensão única em veículos sob a lei nova).
4. Disputa técnica: quesitos e urgência em `tutela-e-pericia-securitaria`.
5. Terceiro prejudicado / RC: `legitimidade-polos-e-fronteiras-seguro`.

Ramos de danos fora do recorte (rural, garantia, crédito, transporte de carga, grandes riscos do Capítulo III da Res. 496) ⇒ `PENDENTE DE FONTE` / `FORA DO RECORTE`. Proteção veicular de associação ⇒ `triagem-seguros-sinistros`.

## 5. Saída e controles

Quadro de regras aplicáveis + valores com origem + faltas + argumentos com tensões.  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `FORA DO RECORTE`.

**Salvamento — hipótese da Lei 15.040:** art. 67 § 5º (`context/lei-15040-2024.md:424`): a seguradora suporta a totalidade das despesas das medidas que expressamente recomendar para o caso específico, ainda que excedam o limite pactuado. Pedir recomendação expressa e comprovantes; não cortar ao teto/20% essa hipótese. Preservar § 2º (prevenção ordinária/manutenção não é salvamento, `context/lei-15040-2024.md:418`) e § 3º (medidas notoriamente inadequadas, `context/lei-15040-2024.md:420`); não afirmar regime do caso.

## Calculo

Script: `calc_seguros_valores.py` (versão 0.1.1), conta `salvamento`: reembolso de despesas de contenção ou salvamento (art. 67), nas duas hipóteses de regime. Gravar o JSON com os campos abaixo (cada valor como texto, com o documento no campo de fonte) em `calc-entrada.json` na pasta privada do caso, pela ferramenta Write, e rodar um comando só: `python3 <script> --entrada <pasta-privada>/calc-entrada.json`, sem `cd`, `;`, `&&`, pipe ou JSON na linha de comando. O Bash serve só para o script; a revisão final e o template se leem pela ferramenta Read. Na entrega, não citar caminho do arquivo de entrada nem da pasta: dizer só que a conta foi conferida pelo script, com a versão. Achar o script, nesta ordem: (1) `<pasta-base>/../../scripts/calc_seguros_valores.py`, a partir da pasta base desta skill; (2) `find "$HOME" -name calc_seguros_valores.py -path '*/scripts/*'` e, vazio, o mesmo em `/`; havendo mais de um, usar o que responde `"versao": "0.1.1"` a `--versao`; (3) sem Python ou sem arquivo, conta aberta. Exit 0: usar o resultado com a memória e a contraprova; 2: pedir ao advogado o dado em forma inequívoca, sem normalizar; 3: entregar a `formula_aberta` com `[VERIFICAR]` e o motivo. O script não decide estado, quitação nem regime.

```flags
--entrada   arquivo   opcional   JSON; sem ele, entrada padrao
--versao   flag   opcional   imprime a versao
```
```campos
# script: calc_seguros_valores.py conta=salvamento
conta   enum   obrigatoria   conciliacao|acordo|salvamento
despesas_salvamento   lista   obrigatoria   ao menos 1 despesa
despesas_salvamento[].valor   valor   obrigatoria   -
despesas_salvamento[].recomendada_expressamente   bool   obrigatoria   true so com documento da seguradora
despesas_salvamento[].excluida   enum   opcional   nao|prevencao_ordinaria|notoriamente_inadequada
despesas_salvamento[].fonte   texto   opcional   documento e pagina
limite_pactuado_status   enum   obrigatoria   pactuado|nao_pactuado|nao_informado
limite_pactuado   valor   condicional   obrigatorio se limite_pactuado_status = pactuado
limite_maximo_indenizacao   valor   condicional   obrigatorio se limite_pactuado_status = nao_pactuado
```

## Conta aberta

Sem script, fazer a conta à mão por `context/calculo-valores.md` §3 (fórmula com fonte, tabela de passos e caso resolvido) e escrever "conta não conferida por script". Lei 15.040: recomendadas expressamente (totalidade, art. 67 § 5º) + mín(demais, limite pactuado ou 20% do limite máximo de indenização, § 4º); com recomendadas e demais juntas, mostrar as leituras A (recomendadas fora do limite) e B (dentro), sem escolher. Regime anterior: mín(todas, limite fixado no contrato) (CC 771 par. ún., revogado); sem limite pactuado, fórmula. Hipóteses diferentes ficam lado a lado.
