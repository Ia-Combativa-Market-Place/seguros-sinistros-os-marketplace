---
name: reconsideracao-e-ouvidoria-seguro
description: "Minuta o pedido de reconsideração da recusa e o pedido dos documentos da regulação, controla a suspensão da prescrição pelo pedido de reconsideração (uma única vez, além das causas do Código Civil), e descreve canais administrativos (ouvidoria, Consumidor.gov.br, meios alternativos) apenas no limite do que o corpus capturou."
---

# Reconsideração, documentos da regulação e canais administrativos

**Guidance only.** Minuta e controle de datas; protocolo, resposta e suspensão só existem com documento.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Recusa (data de ciência, meio), cronologia, matriz de `analise-recusa-sinistro`, documentos novos, objetivo (reverter, rever valor, obter documentos).

## 2. Pedido de reconsideração

Conteúdo: identificação do sinistro; fundamentos da recusa e resposta ponto a ponto (da matriz); documentos novos; pedido de entrega dos documentos da regulação que fundamentaram a recusa e do relatório comum (arts. 82–83 — `context/lei-15040-2024.md:484-488`); pedido de decisão final fundamentada; reserva de direitos.

**Prescrição (sob a hipótese da Lei 15.040):** além das causas previstas no Código Civil, a prescrição da pretensão de indenização ou capital será suspensa uma única vez, quando a seguradora receber pedido de reconsideração da recusa de pagamento, e a suspensão cessa no dia em que o interessado for comunicado pela seguradora de sua decisão final (art. 127 e § ún. — `context/lei-15040-2024.md:738-740`). Consequências práticas:

- só **um** pedido suspende; reconsiderações seguintes não;
- o marco é o **recebimento** pela seguradora: guardar comprovante de entrega (sem ele, `PENDENTE DE PROVA`);
- no regime anterior, a referência é a Súmula 229 (O pedido do pagamento de indenização à seguradora suspende o prazo de prescrição até que o segurado tenha ciência da decisão — `context/stj-sumulas-ramos.md:229-232`), 🟡 de atualidade — tensão **T7**.

Registrar na cronologia `reconsideracao` (data de recebimento + comprovante) e, depois, a data da decisão final.

## 3. Canais administrativos — só o que o corpus sustenta

| Canal | O que há no corpus | Como usar |
|---|---|---|
| Consumidor.gov.br / ouvidoria | página informativa da Susep: reclamações registradas no Consumidor.gov.br (conforme Circular Susep nº 643/2021); ouvidoria tem até 10 dias; consumidor tem até 20 dias para comentar (`context/susep-pagina-reclamar.md:20-22`) | **fonte secundária**; a Circ. 643/2021 **não foi capturada** (L8) ⇒ prazos de 10/20 dias não são citados como norma; ⚪ sem fonte normativa |
| Meios alternativos e arbitragem | Lei art. 129: por instrumento assinado pelas partes, no Brasil e sob direito brasileiro (`context/lei-15040-2024.md:748`); divulgação dos conflitos regulamentada pela Susep (`:750`) | só se houver instrumento assinado no caso; as minutas das consultas públicas (`context/susep-noticia-consulta-adr-2026.md`, `context/susep-noticia-consulta-adr-2025.md`) **não foram capturadas** (L7) |
| Representação à Susep/órgão fiscalizador | ato normativo específico não capturado | `PENDENTE DE FONTE` |

Não inventar canal, formulário, prazo ou efeito suspensivo para reclamação administrativa. Reclamação em ouvidoria **não** é tratada como pedido de reconsideração para fins do art. 127 sem análise do advogado (🟡).

## 4. Saída e controles

Minuta de reconsideração + pedido de documentos + quadro de canais com estado de fonte + cronologia atualizada.  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA` ou `PENDENTE DE FONTE`.
