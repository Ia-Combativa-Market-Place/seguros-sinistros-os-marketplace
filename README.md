# Seguros e Sinistros OS

Marketplace do plugin **seguros-sinistros-os** (versão 0.1.1), da Sbroggio Advocacia & IA Combativa. Apoio ao advogado do **segurado ou do beneficiário** no sinistro, da apólice ao recebimento: triagem, mapa de cobertura, matriz temporal condicional (Lei 15.040/2024 × regime anterior), aviso, dossiê, pedidos complementares, análise de recusa, reconsideração, acordo, cobrança, tutela e perícia, conciliação e prestação de contas — com cronologia única, fonte local e revisão final antes de toda entrega. As contas em reais (conciliação, acordo e reembolso de salvamento) saem de um script determinístico, só Python padrão e sem rede, com a memória de cálculo; sem Python, a skill entrega a conta aberta. Escopo e limites no [README do plugin](seguros-sinistros-os/README.md).

Produto vendido sob licença de uso: o código está em repositório público para viabilizar a instalação, mas não é software livre. Condições em [LICENSE](LICENSE).

## Instalação

- **Claude Desktop (Cowork):** Personalização → Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório → `https://github.com/Ia-Combativa-Market-Place/seguros-sinistros-os-marketplace` → Sincronizar; depois instale **seguros-sinistros-os**.
- **Claude Code:** `claude plugin marketplace add Ia-Combativa-Market-Place/seguros-sinistros-os-marketplace` e `claude plugin install seguros-sinistros-os@seguros-sinistros-os-marketplace`.

Depois de instalar, rode `/seguros-sinistros-install` e conduza o caso por `/seguros-sinistros-master`. Toda entrega é minuta para revisão do advogado; o plugin não é parecer jurídico, não confirma cobertura nem pagamento e não substitui o advogado.

Suporte: pelo canal indicado no manual entregue na compra.
