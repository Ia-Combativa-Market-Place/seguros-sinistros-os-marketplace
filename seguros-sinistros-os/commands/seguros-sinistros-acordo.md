---
description: "Estruturar proposta de acordo conforme os parâmetros informados."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[parâmetros de negociação, valores com documento, proposta da seguradora]"
---

# /seguros-sinistros-acordo

Entrada: $ARGUMENTS

Executar a skill `seguros-sinistros-os:proposta-de-acordo-sinistro`. Conferir os poderes na procuração é do advogado; não bloquear nem gerar pendência pela falta de procuração, mandato ou poderes; valor nunca inventado; travas dos arts. 117 e 125 da Lei 15.040.

**Skill a acionar:** `skills/proposta-de-acordo-sinistro/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
