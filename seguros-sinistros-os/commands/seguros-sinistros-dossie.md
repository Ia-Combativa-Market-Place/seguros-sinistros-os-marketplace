---
description: "Organizar documentos, cronologia e checklist derivado das condições do caso."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[documentos recebidos e condições da apólice]"
---

# /seguros-sinistros-dossie

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:dossie-documental-sinistro`. Checklist só a partir da lista arrolada nas condições; sem elas, `PENDENTE DE PROVA`.

**Skill a acionar:** `skills/dossie-documental-sinistro/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
