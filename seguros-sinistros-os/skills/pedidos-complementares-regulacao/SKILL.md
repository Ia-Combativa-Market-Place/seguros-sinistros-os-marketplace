---
name: pedidos-complementares-regulacao
description: "Responde aos pedidos de documentos complementares da seguradora e controla datas e suspensões dos prazos de manifestação sobre cobertura e de pagamento por marco, ramo e regime, sempre como tabela condicional com fonte — nunca como prazo único."
---

# Pedidos complementares e controle de prazos da regulação

**Guidance only.** Esta skill controla datas; não declara decadência, mora ou prazo vencido como fato consumado. Qual o prazo? recebe **tabela condicional**, nunca um número.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Cronologia (aviso, reclamação, data da reclamação completa), cada pedido da seguradora (data, texto, justificativa), cada atendimento (data, comprovante), ramo, importância segurada, regime em discussão (de `regime-temporal-seguro`).

**Ausência documental não é inexistência do fato:** orçamento, aviso ou outro documento não anexado significa fato não documentado no material recebido, nunca fato não ocorrido. Sem prova, não afirmar nem negar sua existência ou apresentação à seguradora. Registrar reclamação completa e sua data como não documentadas, pedir os documentos/comprovantes e manter a pendência de prova; não concluir que a reclamação não ocorreu ou não estava completa só pela falta de anexo. Aplicar também à cronologia, ao resumo e à revisão.

## 2. O pedido é legítimo?

Sob a Lei 15.040: o pedido deve ser **justificado** e de documento que o interessado **possa produzir** (art. 86 § 2º e art. 87 § 2º — `context/lei-15040-2024.md:498`, `:512`). No regime infralegal anterior: outros documentos só no caso de dúvida fundada e justificável (Circ. 621 art. 41 — `context/circular-susep-621-2021.md:363-365`; Circ. 667 art. 47 — `context/circular-susep-667-2022.md:339-340`). Classificar cada pedido: previsto nas condições · complementar justificado · sem justificativa · reiterado (mesmo objeto) · impossível de produzir. Responder por escrito, entregando o possível e motivando o impossível.

## 3. Tabela condicional de prazos

| Marco | Lei 15.040 (hipótese de regência) | Res. CNSP 496 — só danos | Regime infralegal anterior (L4) | Tensão |
|---|---|---|---|---|
| Manifestação sobre cobertura | 30 dias contado da data de apresentação da reclamação ou do aviso de sinistro … acompanhados de todos os elementos necessários, sob pena de decair do direito de recusá-la (art. 86 — `context/lei-15040-2024.md:494`) | 30 dias da reclamação para regular e se manifestar, sob pena de decair (art. 28 — `context/cnsp-496-2026-dou.md:291`); até 120 dias nos seguros do Capítulo III (§ 2º — `:295`) | danos: liquidação em até 30 dias da entrega de todos os documentos básicos e recusa comunicada nesse prazo (Circ. 621 arts. 43 e 46 — `context/circular-susep-621-2021.md:368-370`, `:387-389`); pessoas: Circ. 667 art. 48 (`context/circular-susep-667-2022.md:341-343`) | T5, T6 |
| Suspensão por pedido complementar | suspende por no máximo 2 (duas) vezes, recomeçando no primeiro dia útil subsequente ao atendimento (art. 86 § 3º — `context/lei-15040-2024.md:500`); três hipóteses (§ 4º — `context/lei-15040-2024.md:502`): **1 vez** em veículos automotores, qualquer que seja a importância segurada; **1 vez** nos demais seguros até 500 salários mínimos vigentes; **até 2 vezes** nos demais seguros acima desse limite | não há regra expressa de suspensão nos arts. 26–29 lidos | suspende e volta a correr do dia útil seguinte ao atendimento, sem limite numérico expresso (Circ. 621 art. 43 § 1º — `context/circular-susep-621-2021.md:371-374`) | T5 |
| Prazo superior por complexidade | autoridade pode fixar, limite 120 dias (art. 86 § 5º — `context/lei-15040-2024.md:504`) | Susep pode fixar, limite 120 dias (art. 28 § 1º — `context/cnsp-496-2026-dou.md:293`) | — | ⚪ sem ato específico capturado |
| Pagamento após reconhecida a cobertura | 30 dias (art. 87 — `context/lei-15040-2024.md:508`); suspensão até 2 vezes; **1 vez** em veículos, vida e integridade física e seguros até 500 SM (§§ 3º–4º — `:514-516`) | 30 dias do término da regulação ou do prazo máximo do art. 28, o que ocorrer primeiro (art. 29 — `context/cnsp-496-2026-dou.md:297`); até 120 no Capítulo III (`:301`) | mesmo prazo do art. 43 / art. 48 (liquidação) | T5 |
| Recusa | expressa e motivada, sem inovar o fundamento depois, salvo quando a seguradora posteriormente tomar conhecimento de fatos que antes desconhecia (art. 86 § 6º — `context/lei-15040-2024.md:506`) | — | comunicação formal com justificativa (Circ. 621 art. 46) | — |
| Mora da seguradora | multa de 2% sobre o montante devido corrigido, juros legais e perdas e danos desde quando deveria ter pago (art. 88 — `context/lei-15040-2024.md:522`) | — | juros de mora a partir do fim do prazo, com atualização (Circ. 621 art. 43 § 2º — `context/circular-susep-621-2021.md:375-377`) | índices fora do corpus ⇒ valores `PENDENTE DE FONTE` |
| Adiantamento | apurada quantia parcial, adiantamentos em até 30 dias (art. 77 § ún. — `context/lei-15040-2024.md:464`) | — | — | — |

Prazo pedido para tema sem fonte no corpus (ex.: resposta de ouvidoria como norma, ramo fora do recorte) aparece como **⚪ sem fonte**.

## 4. Contagem do caso

Para cada hipótese de regime e cada marco: data inicial (com documento) → suspensões (datas do pedido e do atendimento; quantas a fonte admite) → data provável de término **somente com fonte para o prazo e para a convenção de contagem** → **condição** (se a reclamação estava completa em …, se o seguro é de veículo …). Mostrar as datas lado a lado; **não** escolher uma coluna. Data inicial sem documento ⇒ `PENDENTE DE PROVA`; regime sem data de contratação/renovação/evento ⇒ `BLOQUEADO`.

Sem fonte da convenção de contagem (inclusão/exclusão de dias, dias corridos/úteis, feriados e prorrogação), não preencher término, vencimento ou data-limite. Se o prazo tem fonte, uma conta ilustrativa pode aparecer apenas em quadro separado, com **🟡 Simulação aritmética — convenção sem fonte; não fixa término**, premissas explícitas e rótulo junto de cada data calculada. Não chamar a data de término, nem mesmo simulado, nem usá-la para concluir mora, decadência ou prescrição. Prazo sem fonte recebe ⚪ e nenhuma data calculada, conforme a revisão final.

## 5. Minuta de resposta à seguradora

Entrega do que foi pedido (lista com comprovantes), contestação motivada do pedido sem justificativa/reiterado/impossível, registro da data de atendimento e pedido de manifestação sobre a cobertura dentro do prazo aplicável — sem citar número de dias como certo quando o regime está em aberto.

## 6. Controles

 Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `BLOQUEADO`.
