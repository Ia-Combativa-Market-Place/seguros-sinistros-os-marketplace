---
name: dossie-documental-sinistro
description: "Organiza o dossiê do sinistro: inventário dos documentos recebidos, cronologia única e checklist derivado da lista de documentos que a própria apólice arrola; sem as condições do caso, não fecha checklist por ramo e marca PENDENTE DE PROVA."
---

# Dossiê documental do sinistro

**Guidance only.** O dossiê organiza e aponta faltas; não decide se um documento é exigível e não completa lista por costume de mercado.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Regra-mestra: a lista vem do contrato

- Os elementos necessários à decisão sobre cobertura e à quantificação devem ser expressamente arrolados nos documentos probatórios do seguro (Lei 15.040 art. 86 § 1º e art. 87 § 1º — `context/lei-15040-2024.md:496`, `:510`).
- Na Res. CNSP 496 (danos), a reclamação deve ser acompanhada dos documentos essenciais à regulação do sinistro descritos nas condições contratuais (art. 26 — `context/cnsp-496-2026-dou.md:285`).
- No regime infralegal anterior, as condições devem trazer a listagem dos documentos básicos previstos a serem apresentados para cada cobertura (Circ. Susep 621 art. 41 — `context/circular-susep-621-2021.md:361-365`; pessoas: Circ. 667 art. 47 — `context/circular-susep-667-2022.md:337-340`; vigência não certificada, L4).

Consequência: **não existe checklist genérico e fechado por ramo no corpus.** Sem as condições do caso, o dossiê lista o que pedir à seguradora e fica `PENDENTE DE PROVA`.

## 2. Inventário

| # | documento | emissor | data | páginas | arquivo privado | serve para (marco/cobertura) | estado |
|---|---|---|---|---|---|---|---|

Separar: documentos do contrato (apólice, endossos, condições, proposta, questionário); do evento (boletim, laudos, fotos, notas, orçamentos); de identidade e legitimidade; comunicações com a seguradora; comprovantes de entrega.

## 3. Checklist derivado

Para cada cobertura acionada, copiar a lista **das condições anexadas** (cláusula + página) e marcar: entregue (data/comprovante), pendente, impossível de produzir (com motivo). Documento pedido fora da lista contratual vai para `pedidos-complementares-regulacao` (o pedido precisa ser justificado e possível de produzir — art. 86 § 2º, `context/lei-15040-2024.md:498`).

Custos: correm pela seguradora as despesas da regulação, salvo as realizadas para a apresentação dos documentos predeterminados para comunicação da ocorrência e para prova da identificação e legitimidade do interessado, além de outros documentos ordinariamente em poder do interessado (art. 84 — `context/lei-15040-2024.md:490`).

Pontos por ramo **sem fechar lista** (orientação, não exigência):
- danos/automóvel → ver `sinistro-patrimonial-automovel` (vistoria, orçamentos, documentos do veículo conforme apólice);
- vida/integridade → ver `sinistro-vida-beneficiarios` (prova do evento e da condição de beneficiário conforme apólice);
- ramo fora do recorte (rural, garantia, crédito, transporte, bilhete) ⇒ `PENDENTE DE FONTE` / `FORA DO RECORTE`.

## 4. Cronologia

Preencher os campos do master (`aviso`, `reclamacao`, `pedido_complementar_N`, `atendimento_pedido_N`, `cobertura_reconhecida`, `recusa`, `reconsideracao`, `pagamento`) só com documento. A data em que a reclamação ficou **completa** (todos os elementos arrolados entregues) é registrada à parte, porque é o marco do art. 86 caput (`context/lei-15040-2024.md:494`) e do art. 43 da Circ. 621 (a partir da entrega de todos os documentos básicos, `context/circular-susep-621-2021.md:368-370`).

**Ausência documental não é inexistência do fato:** orçamento, aviso ou outro documento não anexado significa fato não documentado no material recebido, nunca fato não ocorrido. Sem prova, não afirmar nem negar sua existência ou apresentação à seguradora. Registrar reclamação completa e sua data como não documentadas, pedir os documentos/comprovantes e manter a pendência de prova; não concluir que a reclamação não ocorreu ou não estava completa só pela falta de anexo. Aplicar também à cronologia, ao resumo e à revisão.

## 5. Saída e controles

Inventário + checklist derivado + faltas + cronologia.  Estado: `MINUTA PARA REVISÃO HUMANA` (dossiê completo para revisão), `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `FORA DO RECORTE`.
