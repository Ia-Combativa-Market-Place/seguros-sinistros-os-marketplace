---
description: "Conciliar reconhecido × pago e preparar a prestação de contas."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[reconhecimento, comprovantes de pagamento e de repasse]"
---

# /seguros-sinistros-recebimento

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:recebimento-e-prestacao-de-contas-sinistro`. Divergência bloqueia a prestação; comprovante ausente = `PENDENTE DE PROVA`; correção e juros sem fonte = `PENDENTE DE FONTE`.

**Skill a acionar:** `skills/recebimento-e-prestacao-de-contas-sinistro/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
