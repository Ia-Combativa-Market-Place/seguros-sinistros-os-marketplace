---
description: "Revisar minuta, mapa ou pendências do sinistro com revisão final única com crivo e R1–R4."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[material a revisar, apólice, datas e fontes]"
---

# /seguros-sinistros-revisar

Entrada: $ARGUMENTS

Pedir o material real se faltar; sem ele, revisar apenas pendências.

**Skill a acionar:** `skills/revisao-final-seguros-sinistros/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
