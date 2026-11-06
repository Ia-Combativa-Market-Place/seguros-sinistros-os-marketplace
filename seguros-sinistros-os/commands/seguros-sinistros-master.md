---
description: "Conduzir o sinistro do segurado ou beneficiário com triagem, cronologia única, skill da etapa e revisão integral."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[polo, ramo, apólice, datas de contratação/renovação/evento, comunicações e objetivo]"
---

# /seguros-sinistros-master

Entrada: $ARGUMENTS

Invocar a skill `seguros-sinistros-os:seguros-sinistros-master` (ferramenta Skill; ou ler `${CLAUDE_PLUGIN_ROOT}/skills/seguros-sinistros-master/SKILL.md`). Triar antes da produtora e verificar que ela existe. Manter `aviso`, `cobertura_reconhecida` e `pagamento` separados. Nunca responder prazo único nem escolher regime.

**Skill a acionar:** `skills/seguros-sinistros-master/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
