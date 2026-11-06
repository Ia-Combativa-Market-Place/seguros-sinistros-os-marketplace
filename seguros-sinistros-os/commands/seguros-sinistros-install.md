---
description: "Configurar polo, pasta privada por cliente e sinistro, índice e primeiro uso do Seguros e Sinistros OS."
allowed-tools: Read, Glob, Grep, Skill
argument-hint: "[quem você representa, pasta privada e primeiro objetivo]"
---

# /seguros-sinistros-install

Entrada: $ARGUMENTS

Invocar a skill `seguros-sinistros-os:seguros-sinistros-install` (ferramenta Skill; ou ler `${CLAUDE_PLUGIN_ROOT}/skills/seguros-sinistros-install/SKILL.md`). Confirmar o polo (segurado ou beneficiário; seguradora = `FORA DO RECORTE`), a pasta privada e a gravação real, com botões `AskUserQuestion` nas listas fechadas, sem receber autos e sem enviar dados a serviço externo. Orientar `/seguros-sinistros-master`. Suporte: pelo canal indicado no manual entregue na compra. Guidance only; instalação não é parecer jurídico.

**Skill a acionar:** `skills/seguros-sinistros-install/SKILL.md`.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.
