---
name: briefing-cobranca-indenizacao-securitaria
description: "Briefing revisável para a cobrança judicial da indenização ou do capital segurado: competência e foro, legitimidade, prescrição por regime, prova, perícia, tutela e título executivo, cada item com fonte ou 🟡; delega rito e recursos ao plugin Cível por interface, sem tese jurisprudencial apresentada como atual."
---

# Briefing de cobrança da indenização securitária

**Guidance only.** É um **briefing para revisão humana**, não petição pronta e não parecer de êxito. Rito, petição inicial, recursos e cumprimento ficam com o plugin Cível (interface: `acao-indenizatoria`, `tutela-urgencia`, `incidentes-probatorios-e-exibicao`, `producao-antecipada-de-provas`, `cumprimento-de-sentenca`, `apelacao-civel`) — indicar a rota, não copiar a skill.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Dossiê completo, cronologia, matriz de recusa, mapa de cobertura, matriz temporal (`regime-temporal-seguro`), polo provado, valores com documento.

## 2. Itens do briefing (todos com fonte ou 🟡)

| Item | Fundamento capturado | Localizador | Pendência/tensão |
|---|---|---|---|
| Jurisdição | competência absoluta da justiça brasileira para contratos sujeitos à lei | `context/lei-15040-2024.md:752` | ressalva do art. 129 (meios alternativos) |
| Foro | domicílio do segurado ou do beneficiário, salvo opção por domicílio da seguradora ou de agente dela | `context/lei-15040-2024.md:754` | regime anterior: CPC 46/53 (`context/cpc-2015.md:32`, `:72`); CDC 101 I (`context/cdc-8078.md:656`); combinação = pendência (L1) |
| Juizado | JEC para causas de menor complexidade; sem intervenção de terceiros | `context/lei-9099-1995.md:26`, `:102` | rito → plugin Consumidor (`rito-jec-consumidor`) |
| Polo ativo | segurado × beneficiário × terceiro prejudicado × estipulante (substituição processual) | `context/lei-15040-2024.md:190`, `:602` | ver `legitimidade-polos-e-fronteiras-seguro`; coletivo de vida ⇒ `PENDENTE DE FONTE` |
| Terceiro (RC) | ação contra a seguradora em litisconsórcio passivo com o segurado, dispensado quando este não tiver domicílio no Brasil (art. 102 e parágrafo único); Súm. 529; Súm. 537 × art. 101 § ún. | `context/lei-15040-2024.md:598-604`; `context/stj-sumulas-ramos.md:826-831`, `:952-958` | **T2**, 🟡 |
| Denunciação / intervenção | CPC 125 ss.; CDC 101 II (chamamento do segurador pelo réu com seguro de RC) | `context/cpc-2015.md:288-332`; `context/cdc-8078.md:658` | vedada no JEC (`context/lei-9099-1995.md:102`) |
| Prescrição | ver §3 | — | **T7**, L1 |
| Título executivo | contratos de seguro sobre a vida; CPC 784 VI (vida em caso de morte) | `context/lei-15040-2024.md:758-760`; `context/cpc-2015.md:736` | alcance para invalidez/outros não analisado (🟡) |
| Ônus da prova | arts. 59 e 74 da lei; CPC 373 | `context/lei-15040-2024.md:364`, `:450`; `context/cpc-2015.md:504` | — |
| Prova do contrato | todos os meios, vedada prova exclusivamente testemunhal | `context/lei-15040-2024.md:322` | — |
| Documentos da regulação | relatório comum; entrega dos documentos da recusa | `context/lei-15040-2024.md:484-488` | **T1** com JT 232 t. 7 (`context/stj-jurisprudencia-em-teses.md:1235-1240`) |
| Perícia e tutela | CPC 300 e 464 ss. | `context/cpc-2015.md:342`, `:562` | ver `tutela-e-pericia-securitaria` |
| Pedidos de valor | indenização/capital + art. 88 (multa 2%, correção, juros, perdas e danos) | `context/lei-15040-2024.md:522` | índices/juros fora do corpus ⇒ valores `PENDENTE DE FONTE` |
| CDC | relação de consumo, interpretação favorável, defesa em juízo | `context/cdc-8078.md:344`, `:656` | **T4**: a lei não menciona o CDC; JT 232 teses 12–13 (`context/stj-jurisprudencia-em-teses.md:1328`, `:1345-1346`) 🟡 |

## 3. Prescrição por regime (sem número único)

| Pretensão | Lei 15.040 (hipótese) | Regime anterior (hipótese) |
|---|---|---|
| Segurado: indenização, capital, reserva | 1 ano contado da ciência da recepção da recusa expressa e motivada (art. 126 II — `context/lei-15040-2024.md:734`) | CC 206 § 1º II, hoje revogado (redação tachada `context/cc-2002-original.md:128`); JT 230 t. 1: termo inicial na ciência da recusa (`context/stj-jurisprudencia-em-teses.md:920-922`); Súm. 101, 229, 278 (`context/stj-sumulas-ramos.md:105-106`, `:229-232`, `:438-441`) — 🟡 |
| Beneficiário ou terceiro prejudicado | 3 anos contados da ciência do respectivo fato gerador (art. 126 III — `context/lei-15040-2024.md:736`) | JT 98 t. 7: 10 anos para o terceiro beneficiário, CC 205 (`context/stj-jurisprudencia-em-teses.md:597-599`) — 🟡 |
| Suspensão | além das causas do Código Civil, uma única vez pelo pedido de reconsideração, até a comunicação da decisão final (art. 127 — `context/lei-15040-2024.md:738-740`) | Súm. 229 — 🟡 |

Calcular as datas de cada coluna a partir dos documentos (ciência da recusa, fato gerador, reconsideração recebida, decisão final). **Não afirmar** qual coluna rege nem que súmula ou tese continua valendo (L1, L6). Sem regime e evento ⇒ `BLOQUEADO`.

## 4. Riscos e lacunas

Listar: regime em aberto (L1), compilações do STJ anteriores à vigência declarada e sem decisões posteriores (L6), temas sem página capturada (L5), tensões T1–T7 pertinentes, provas faltantes. Tese jurisprudencial **nunca** aparece como entendimento atual.

## 5. Saída e controles

Briefing em tabela — com **todas** as linhas da §2 que tratam de jurisdição/foro, **polo ativo (legitimidade)**, prescrição, ônus da prova, perícia e tutela e título executivo, mesmo quando a resposta for não se aplica ou pendência (omitir a legitimidade é falha) — + roteiro de provas + pedidos possíveis + rota para o Cível + riscos, terminando em `MINUTA PARA REVISÃO HUMANA` (ou pendência).
