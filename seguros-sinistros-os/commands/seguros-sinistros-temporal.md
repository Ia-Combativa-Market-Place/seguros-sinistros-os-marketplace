---
description: "Montar a matriz condicional de regime (Lei 15.040 × regime anterior × Res. CNSP 496)."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[datas de contratação, renovações, evento, aviso e recusa]"
---

# /seguros-sinistros-temporal

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:regime-temporal-seguro`. Colunas condicionais com localizador; nunca afirmar qual regime rege o caso; sem datas, `BLOQUEADO`.

**Skill a acionar:** `skills/regime-temporal-seguro/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
