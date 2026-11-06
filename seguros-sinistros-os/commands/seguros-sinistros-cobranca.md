---
description: "Preparar briefing revisável de cobrança judicial da indenização ou capital."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[dossiê completo, polo e regime]"
---

# /seguros-sinistros-cobranca

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:briefing-cobranca-indenizacao-securitaria` (e `seguros-sinistros-os:tutela-e-pericia-securitaria` se houver urgência ou prova técnica). Prescrição por regime, sem tese apresentada como atual; rito e recursos delegados ao plugin Cível por interface.

**Skill a acionar:** `skills/briefing-cobranca-indenizacao-securitaria/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
