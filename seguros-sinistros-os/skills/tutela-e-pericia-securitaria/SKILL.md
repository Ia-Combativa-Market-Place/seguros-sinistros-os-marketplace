---
name: tutela-e-pericia-securitaria
description: "Organiza pedido de tutela de urgência e prova técnica no sinistro: requisitos com fonte, fatos de urgência documentados, quesitos e assistente técnico revisáveis, sem produzir laudo; exibição de documento e produção antecipada de prova vão ao plugin Cível por interface."
---

# Tutela de urgência e perícia no sinistro

**Guidance only.** Estrutura requisitos, fatos e quesitos para o advogado revisar. Não emite laudo, não estima dano técnico e não afirma que a tutela será concedida.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Cronologia, dossiê, matriz de recusa, documento que mostra a urgência (bem perecendo, despesa essencial, risco ao resultado), relatório de regulação ou a falta dele, pareceres técnicos já existentes.

## 2. Tutela de urgência (CPC)

| Requisito | Fonte | Fato do caso + documento |
|---|---|---|
| probabilidade do direito | CPC art. 300 — `context/cpc-2015.md:342` | cobertura potencial com cláusula; recusa sem motivação ou fora do prazo (hipótese, ver `pedidos-complementares-regulacao`) |
| perigo de dano ou o risco ao resultado útil do processo | idem | prova concreta da urgência |
| Caução pode ser exigida | art. 300 § 1º — `context/cpc-2015.md:344` | capacidade do cliente |
| Liminar ou após justificação | § 2º — `context/cpc-2015.md:346` | — |
| Vedação por irreversibilidade (antecipada) | § 3º — `context/cpc-2015.md:348` | risco de não devolução de valor |
| Responsabilidade por dano da tutela | art. 302 — `context/cpc-2015.md:352-362` | alertar o cliente |
| Tutela antecedente | arts. 303 ss. — `context/cpc-2015.md:368` | prazo de aditamento conforme a fonte |

Argumentos de mérito para a probabilidade vêm só das skills de mérito deste plugin (cobertura, recusa, regime), com as tensões e 🟡 que elas carregam. Nada de direito líquido e certo garantido.

## 3. Documentos da regulação

Antes de pedir em juízo, pedir à seguradora: relatório de regulação documento comum às partes (art. 82 — `context/lei-15040-2024.md:484`) e os documentos que fundamentaram a recusa (art. 83 — `:486-488`). Tensão **T1** com a JT 232, tese 7 (`context/stj-jurisprudencia-em-teses.md:1235-1240`), anterior à lei — 🟡. **Exibição de documento e produção antecipada de prova** (CPC fora do recorte capturado — L10) ⇒ rota plugin Cível (`incidentes-probatorios-e-exibicao`, `producao-antecipada-de-provas`), sem citar artigos não capturados.

## 4. Perícia judicial

| Ponto | Fonte |
|---|---|
| perícia = exame, vistoria ou avaliação | CPC art. 464 — `context/cpc-2015.md:562` |
| em 15 dias da intimação da nomeação: impedimento/suspeição, assistente técnico, quesitos | art. 465 § 1º — `context/cpc-2015.md:580-586` |
| esclarecimentos do perito em 15 dias sobre divergências | art. 477 § 2º — `context/cpc-2015.md:676-680` |
| apreciação motivada do laudo; nova perícia se insuficiente | arts. 479–480 — `context/cpc-2015.md:694-700` |
| ônus | arts. 59 e 74 da Lei 15.040 (`context/lei-15040-2024.md:364`, `:450`); CPC 373 (`context/cpc-2015.md:504`) |

**Quesitos** (minuta): derivar de cada linha da matriz fundamento × prova; perguntas neutras e verificáveis (causa do evento, nexo com o risco coberto, nexo entre eventual agravamento e o sinistro — art. 16, `context/lei-15040-2024.md:128` —, extensão do dano, valor conforme critério da apólice). Não embutir resposta, não pressupor laudo. Indicar o perfil do assistente técnico (área), sem nomear pessoa.

Na regulação administrativa: a seguradora deve empregar peritos especializados quando necessário e informar o conteúdo das apurações quando solicitado (art. 80 — `context/lei-15040-2024.md:474-480`); a remuneração de peritos não pode depender da economia gerada (art. 79 § ún. — `:472`).

## 5. Saída e controles

Quadro de requisitos + fatos/documentos + minuta de quesitos + rota para o Cível.  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA` ou `PENDENTE DE FONTE`.
