---
name: sinistro-vida-beneficiarios
description: "Sinistro de seguro de vida e integridade física para beneficiário ou segurado: indicação e ordem de beneficiários, carência, preexistência, suicídio, causas não excludentes e documentos, só com o que o corpus capturou; declara sempre a falta da norma final de pessoas e a vigência não certificada, sem concluir legitimidade em seguro coletivo."
---

# Sinistro de vida e beneficiários (construção condicionada)

**Guidance only.** Condicionada ao corpus capturado.

**Caminhos:** localizar a raiz pela pasta desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã: namespace `seguros-sinistros-os:<nome>` ou ler `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. Estado: `ESTADO FINAL: <estado>`, só na última linha da resposta. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

> **Limites da fonte:** **L2** — não há resolução final de seguro de pessoas posterior à Lei 15.040 no corpus; a Susep abriu consulta pública em 04/03/2026 (`context/susep-noticia-consulta-pessoas-2026.md:18-22`, notícia). **L4** — Res. CNSP 439/2022 e Circ. Susep 667/2022 estão capturadas, mas a vigência e eventuais alterações não foram certificadas. **Tensão de prazo:** Circ. 667 art. 48 (30 dias da entrega dos documentos básicos) × Lei 15.040 arts. 86–87 (30 dias para a cobertura e 30 dias para pagar após reconhecida) — não combinadas. A saída **reproduz este bloco com os códigos literais `L2` e `L4`**, não só a paráfrase.

Não é inventário nem partilha: disputa entre herdeiros sobre o capital vai ao plugin de Família Extrajudicial.

**Localizadores:** C05 `context/jurisprudencia-verificada.md:53`; C06 `context/jurisprudencia-verificada.md:63`; C09 `context/jurisprudencia-verificada.md:93`.

## 1. Entrada

Apólice/certificado individual ou coletivo, proposta e questionário de saúde, indicação de beneficiários e alterações (com datas), dados do estipulante (coletivo), prova do evento (óbito, invalidez), datas de contratação, renovações e aumentos de capital, pagamentos de prêmio, comunicações e recusa.

## 2. Regras capturadas (Lei 15.040, hipótese de regência)

| Tema | Regra | Localizador |
|---|---|---|
| Indicação | livre indicação; salvo renúncia do segurado, substituição por ato entre vivos ou de última vontade; seguradora não cientificada se exonera pagando ao antigo beneficiário | `context/lei-15040-2024.md:650-654` |
| Falta de indicação | metade ao cônjuge, restante aos herdeiros; separado de fato → companheiro; sem beneficiários, quem provar dependência; capital não identificado no prazo prescricional vai ao Funcap | `context/lei-15040-2024.md:656-664` |
| Não é herança | capital por morte não é considerado herança para nenhum efeito | `context/lei-15040-2024.md:668` |
| Renúncia/redução | É nulo, no seguro sobre a vida e a integridade física próprias, qualquer negócio jurídico que direta ou indiretamente implique renúncia ou redução do crédito ao capital segurado ou à reserva matemática, ressalvadas as atribuições feitas em favor do segurado ou dos beneficiários a título de empréstimo técnico ou resgate. Não presumir incidência das ressalvas sem prova no caso concreto. | `context/lei-15040-2024.md:672` |
| Carência | só em vida própria (morte) e integridade própria (invalidez por doença); vedada em renovação; até metade da vigência; sinistro na carência → devolução do prêmio ou reserva; com carência, não se nega por preexistência | `context/lei-15040-2024.md:674-682` |
| Preexistência | exclusão lícita, mas só sem carência e se o segurado, questionado claramente, omita voluntariamente | `context/lei-15040-2024.md:684-686` |
| Suicídio | só o suicídio **voluntário** antes de 2 anos de vigência afasta o capital (art. 120 caput); aumento de capital: perde-se só a **quantia acrescida** (§ 1º); grave ameaça ou legítima defesa de terceiro **fora** da carência (§ 3º); sem nova carência na renovação/substituição (§ 2º); nula a exclusão de suicídio de qualquer espécie (§ 4º); devolução da reserva matemática na carência (§ 5º) | `context/lei-15040-2024.md:688-698` |
| Causas não excludentes | trabalho, serviço militar, atos humanitários, transporte arriscado, prática desportiva | `context/lei-15040-2024.md:700` |
| Impenhorabilidade | capitais por morte ou perda da integridade são impenhoráveis e não sub-rogam | `context/lei-15040-2024.md:702`; Res. 439 art. 19 (`context/cnsp-439-2022.md:234-236`) |
| Agravamento | em vida/integridade, só diferença de prêmio | `context/lei-15040-2024.md:130` |
| Defesas posteriores ao sinistro | não oponíveis quando o risco é vida/integridade | `context/lei-15040-2024.md:448` |
| Coletivo | alteração prejudicial exige anuência de 3/4 do grupo; resolução por inadimplemento só 90 dias após notificação ao estipulante | `context/lei-15040-2024.md:704-706`, `context/lei-15040-2024.md:156` |
| Título executivo | contratos de seguro sobre a vida; CPC art. 784 VI (morte) | `context/lei-15040-2024.md:758-760`; `context/cpc-2015.md:736` |
| Aviso | beneficiário tem os deveres do art. 66, no que couber; vedada cláusula de prazo máximo para comunicar (Res. 439 art. 20) | `context/lei-15040-2024.md:410`; `context/cnsp-439-2022.md:237-238` |
| Prazos | art. 86 (cobertura) e art. 87 (pagamento; **suspensão única** em vida e integridade física — § 4º) | `context/lei-15040-2024.md:494`, `:508`, `:516` |
| Regime infralegal | liquidação em até 30 dias da entrega dos documentos básicos (Circ. 667 art. 48) | `context/circular-susep-667-2022.md:341-343` |

Súmulas (texto capturado, 🟡 de atualidade — compilação de 05/12/2025, anterior à vigência declarada da lei): 610 suicídio (`context/stj-sumulas-ramos.md:1152-1158`) — confrontar com art. 120 (que fala em **reserva matemática** e nulidade da exclusão); 616 mora do prêmio (`:1227-1233`); 620 embriaguez (`:1498-1501`). JT 98 tese 7 (prazo de 10 anos para o terceiro beneficiário, CC 205 — `context/stj-jurisprudencia-em-teses.md:597-599`) é do regime anterior — T7.

**Regime anterior — CC 791 (revogado):** se o segurado não renunciar à faculdade, **ou** se o seguro não tiver como causa declarada a garantia de alguma obrigação, é lícita a substituição do beneficiário, por ato entre vivos ou de última vontade (`context/cc-2002-original.md:380`). Preservar a alternativa **ou**; não converter em requisitos cumulativos com **e**. Parágrafo único: pagamento ao antigo beneficiário (`:382`); não confundir com a Lei 15.040.

## 3. Legitimidade

- Individual: mapear beneficiário indicado (documento e data da indicação) × beneficiário legal (art. 115) — com a cronologia de substituições.
- **Coletivo:** a leitura conjunta arts. 30–32 × 113–115 × Tema 1.112 (só via JT 232 t. 1, `context/stj-jurisprudencia-em-teses.md:1119-1126`, L5) **não foi feita**. Fora dos pontos específicos C03/C04 incorporados abaixo, qualquer conclusão sobre quem responde pelo dever de informar, quem pode cobrar ou se uma cláusula vale perante o aderente ⇒ `PENDENTE DE FONTE`. Mapear os fatos com `legitimidade-polos-e-fronteiras-seguro`.


**Julgados incorporados:** C03 e C04 em `context/jurisprudencia-verificada.md` permitem responder, respectivamente, sobre alteração de beneficiário vedada por acordo e distinção entre segurada principal e mero terceiro no caso histórico. Nesses pontos delimitados, não marcar falta de fonte só por ser coletivo. Não estender ao Tema 1.112, dever geral de informar ou outra controvérsia coletiva: L5 permanece. Exigir prova para aplicar os fatos a peça concreta; não contar prazo sem datas. C03 examinou a ciência da estipulante e o acesso da seguradora à restrição (item 8, URL em C03; `context/jurisprudencia-verificada.md:35`); não negar esse exame.

## 4. Prescrição

Lei 15.040: beneficiário — 3 anos da ciência do fato gerador (art. 126 III — `context/lei-15040-2024.md:736`); segurado (ex.: invalidez) — 1 ano da ciência da recusa (art. 126 II — `:734`); suspensão única na reconsideração (art. 127 — `:738-740`). Regime anterior: Súm. 101 (segurado em grupo — `context/stj-sumulas-ramos.md:105-106`), Súm. 278 (invalidez — `:438-441`), JT 98 t. 7 (beneficiário). Na análise temporal pedida, sem regime e evento ⇒ `BLOQUEADO` (T7, L1). Classificar segurada principal × terceiro, sem escolher ou contar prazo, não aciona essa trava.

## 5. Saída e controles

Óbito dentro da vigência, inclusive do novo prazo de um endosso, satisfaz apenas a condição temporal: **não basta para afirmar que o capital é devido**. Conferir causa da morte, cobertura, carência e exclusões, com suas condições e ressalvas (`context/lei-15040-2024.md:674-698`). Se faltarem esses elementos, manter o pagamento condicional e indicar a prova ou fonte necessária. Essa condição acompanha também a hipótese favorável à seguradora, o resumo, o crivo e R1–R4; ressalva posterior não corrige conclusão incondicional anterior.

Bloco de limites (L2/L4/tensão) + mapa de beneficiários + checagem de carência/preexistência/suicídio/causas + documentos + prazos condicionais.  Estado: `MINUTA PARA REVISÃO HUMANA` (só para o que está sustentado), `PENDENTE DE FONTE` (coletivo, regra infralegal final), `PENDENTE DE PROVA` ou `BLOQUEADO`.

Pedir instrumento de indicação/substituição e documento de eventual renúncia do segurado; não afirmar troca irrestrita nem legitimidade conclusiva (`context/lei-15040-2024.md:652-654`).
