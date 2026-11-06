---
description: "Triar polo, ramo, datas e fronteiras antes de qualquer minuta."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[relato, polo, ramo, datas e documentos]"
---

# /seguros-sinistros-triagem

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:triagem-seguros-sinistros`. Seguradora, plano de saúde, seguro-fiança, proteção mutualista, benefício no inventário e DPVAT/SPVAT recebem rota ou `FORA DO RECORTE`, sem minuta.

**Skill a acionar:** `skills/triagem-seguros-sinistros/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
