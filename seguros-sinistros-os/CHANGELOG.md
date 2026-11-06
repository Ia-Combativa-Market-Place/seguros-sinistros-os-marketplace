# Changelog — Seguros e Sinistros OS

## 0.1.1 — 06/11/2026

- **Script de cálculo** `scripts/calc_seguros_valores.py` (só biblioteca padrão, sem rede, `Decimal` com arredondamento metade para cima, saída JSON com a regra e a fonte de cada número): conciliação do recebimento, comparação de valores do acordo e reembolso de despesas de salvamento do art. 67 da Lei 15.040, lado a lado com o regime anterior, sem escolher o regime.
- As skills `recebimento-e-prestacao-de-contas-sinistro`, `proposta-de-acordo-sinistro` e `sinistro-patrimonial-automovel` ganham as seções `## Calculo` e `## Conta aberta`; nova conta aberta em `context/calculo-valores.md`.
- Valor sem documento não vira R$ 0; formato ambíguo (`k`, notação exponencial, sinal, ponto decimal) é recusado, sem normalizar.
- Art. 127 da Lei 15.040 resumido pela letra em todas as skills e no template da revisão final: além das causas do Código Civil, a prescrição se suspende uma única vez com o pedido de reconsideração da recusa, e a suspensão cessa no dia da comunicação da decisão final. A redução anterior ("suspensão única na reconsideração") podia levar a dizer que a reconsideração era a única causa de suspensão.
- Ícone do plugin em `.claude-plugin/icon.png` e linha de instalação pelo Claude Code no README.
- Prazos, atualização monetária, juros e aplicação de franquia continuam sem script: o motivo está no manual, em "O que o plugin NÃO faz".

## 0.1.0 — 06/11/2026

- Primeira versão publicada: 18 skills, 14 comandos, revisão final única com crivo e R1–R4.
