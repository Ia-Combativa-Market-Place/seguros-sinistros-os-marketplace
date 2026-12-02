# Seguros e Sinistros OS

`seguros-sinistros-os` · versão 0.1.1 · Sbroggio Advocacia & IA Combativa · suporte pelo canal indicado no manual entregue na compra.

Plugin para o **advogado do segurado ou do beneficiário** (pessoa física ou jurídica) que conduz um sinistro da apólice até o recebimento. Duas portas: **`/seguros-sinistros-install`** (polo, pasta privada, primeiro uso, com botões nas escolhas fechadas) e **`/seguros-sinistros-master`** (orquestra a etapa e a revisão final).

> **Não é parecer jurídico e não substitui o advogado.** Toda saída é minuta ou mapa para revisão humana. **Não foi testado no Cowork nativo** (instalação por marketplace, renderização dos botões e backend do Cowork não foram verificados); a verificação desta versão é local, por CLI e fixtures fictícias.

## Instalação pelo marketplace

No Claude Desktop (Cowork): Personalização → Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório → `https://github.com/Ia-Combativa-Market-Place/seguros-sinistros-os-marketplace` → Sincronizar; depois confira `seguros-sinistros-os` e instale. No Claude Code: `/plugin install seguros-sinistros-os --marketplace Ia-Combativa-Market-Place/seguros-sinistros-os-marketplace`. Não use endereço de checkout nem envio de arquivo.

Selecione uma pasta privada por cliente e sinistro e inicie `/seguros-sinistros-install`; depois, `/seguros-sinistros-master`. Se houver erro, registre a mensagem e peça suporte sem enviar documentos sigilosos. O pacote de manual e capa é material de apoio, não mecanismo de instalação.

## O que faz

- **Cronologia única** com marcos separados: `aviso`, `cobertura_reconhecida` e `pagamento` (mais reclamação, pedidos complementares, recusa, reconsideração).
- **Mapa de cobertura** da apólice anexada, item a item com cláusula e página.
- **Matriz temporal condicional**: Lei 15.040/2024 × regime anterior (CC 757–802, DL 73) × Res. CNSP 496/2026 (danos), com localizador — sem escolher o regime do caso.
- **Prazos por marco, ramo e regime**, em tabela condicional com fonte; nunca um "prazo único".
- Aviso de sinistro, dossiê documental, resposta a pedidos complementares, análise de recusa, reconsideração, particularidades de danos/automóvel e de vida, proposta de acordo, briefing de cobrança judicial, tutela e perícia, conciliação de pagamento e prestação de contas.
- **Contas em reais conferidas por script** (`scripts/calc_seguros_valores.py`, só Python padrão, sem rede): conciliação do recebimento (diferença, honorários contratuais, líquido), comparação de valores do acordo e reembolso de salvamento do art. 67 nas duas hipóteses de regime, sem escolher. Valor sem documento não vira R$ 0. Sem Python, conta aberta passo a passo (`context/calculo-valores.md`), marcada como não conferida por script.
- **Revisão final única:** crivo item a item e R1–R4; revisão interna pelo mesmo modelo, sem alegação de independência.

## O que NÃO faz

- Não atua para a seguradora, corretor ou regulador (sem modo dual).
- Não trata plano de saúde, seguro-fiança, proteção patrimonial mutualista, benefício de seguro no inventário, DPVAT/SPVAT nem ramos rural, garantia, crédito, transporte e bilhete (`FORA DO RECORTE`, com rota).
- Não afirma qual regime rege o caso, não confirma cobertura nem pagamento, não promete procedência.
- Não cita jurisprudência como "entendimento atual": as compilações do STJ capturadas são de 2025, anteriores à vigência declarada da lei.
- Não calcula correção monetária nem juros (índices fora do corpus).
- Não envia dados a serviço externo; dados do caso ficam na pasta privada do advogado.

## Funções bloqueadas por fonte nesta versão

Afirmar o regime aplicável ao caso concreto (sem regra transitória localizada e sem jurisprudência temporal capturada) · data de vigência da Lei 15.040 como fato da lei (só declarada pela Susep) · checklist documental fechado por ramo sem as condições do caso · tese jurisprudencial atual · correção, juros e saldo atualizado · prazos de ouvidoria como norma (Circ. Susep 643/2021 não capturada) · conteúdo de minutas de consultas públicas · norma final de seguro de pessoas · legitimidade conclusiva em seguro coletivo de vida · DPVAT/SPVAT e outros ramos · exibição de documento e produção antecipada de prova (delegadas ao plugin Cível).

Nenhuma das 18 skills do rol ficou inteiramente bloqueada; as funções acima ficam `PENDENTE DE FONTE` ou `BLOQUEADO` dentro delas.

## Estrutura

- `skills/` — 18 skills (4 de portas, triagem e revisão + 14 de mérito), uma `SKILL.md` por pasta.
- `commands/` — 14 comandos (2 portas, `/seguros-sinistros-revisar` e 11 atalhos de percurso).
- `context/` — cópias **byte a byte** das fontes oficiais capturadas (cada arquivo traz no topo URL, data de captura e SHA-256 do bruto); índice em [`context/INDICE.md`](context/INDICE.md).
- `scripts/calc_seguros_valores.py` — script de cálculo chamado pelas skills via Bash, nunca por hook.
- `hooks/hooks.json` — `SessionStart` apenas com `echo`.

Uso sujeito à [LICENCA](LICENCA) e à revisão do advogado.
