---
name: recebimento-e-prestacao-de-contas-sinistro
description: "Concilia o valor reconhecido ou decidido com o efetivamente pago, por comprovante, e prepara a prestação de contas ao cliente; divergência bloqueia a prestação, comprovante ausente fica PENDENTE DE PROVA e correção, juros e índices sem fonte no corpus ficam PENDENTE DE FONTE."
---

# Recebimento e prestação de contas do sinistro

**Guidance only.** Conciliação documental e minuta de prestação de contas. Não calcula correção monetária nem juros com índice que não esteja nos documentos do caso, e não dá pagamento por recebido sem comprovante.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

**Fato negativo ou já realizado:** toda frase que diz que algo não aconteceu, não foi entregue/recebido, ou que alguém já fez algo, tem documento na entrada que prove? Se não, reescrever como não consta no material / a confirmar. Conferir também minuta, cronologia, resumo e revisão; corrigir a frase no corpo, não só apontar a falta no crivo.

## 1. Entrada

Documento de reconhecimento da cobertura ou decisão (carta, termo de acordo, sentença), valores e itens reconhecidos, adiantamentos, franquia/deduções informadas, comprovantes de pagamento (data, valor, conta, pagador), contrato de honorários e despesas autorizadas pelo cliente.

## 2. Conciliação (cada número com documento)

| # | item | reconhecido (documento/página) | pago (comprovante) | data do pagamento | diferença | explicação documentada | estado |
|---|---|---|---|---|---|---|---|

Regras:
1. **Reconhecido ≠ pago.** `cobertura_reconhecida` e `pagamento` são campos distintos da cronologia; pagamento só com comprovante. Sem comprovante ⇒ `PENDENTE DE PROVA`.
2. **Divergência bloqueia.** Qualquer diferença sem explicação documentada (dedução não prevista, franquia não pactuada, item faltante) ⇒ `BLOQUEADO` para a prestação de contas final; gerar o quadro de divergências, a conta de conciliação documental da seção 4 e a minuta de questionamento à seguradora, sem prestação liberatória.
3. **Adiantamentos:** a lei prevê adiantamentos em até 30 dias quando apuradas quantias parciais (art. 77 § ún. — `context/lei-15040-2024.md:464`); somá-los com comprovante.
4. **Valor fundamentado:** o valor apurado deve ser apresentado de forma fundamentada, sem inovar posteriormente, salvo quando a seguradora vier a tomar conhecimento de fatos que anteriormente desconhecia (art. 87 § 6º — `context/lei-15040-2024.md:520`); pedir a memória se não veio.
5. **Critério mais favorável** em dúvida sobre fórmula de apuração, vedado enriquecimento sem causa (art. 81 — `context/lei-15040-2024.md:482`).

## 3. Mora e encargos

Toda afirmação ou negativa de mora é condicional ao regime, ao prazo e aos marcos documentados. Preservar a premissa em cada conclusão, inclusive resumo, crivo e R1–R4: se o art. 87 reger e os marcos estiverem demonstrados, avaliar o pagamento naquele prazo; sem essa premissa, não afirmar nem negar mora. O comprovante prova o pagamento, não sua pontualidade em qualquer regime; pagar o principal tampouco elimina eventual mora anterior. Separar parcela paga e saldo controvertido, sem converter a condição de uma delas em conclusão geral.

Se o pagamento ocorreu depois do prazo (hipótese dos arts. 86–87 ou da regra aplicável ao regime — ver `pedidos-complementares-regulacao`): art. 88 prevê multa de 2% (dois por cento) sobre o montante devido, corrigido monetariamente, sem prejuízo dos juros legais e da responsabilidade por perdas e danos (`context/lei-15040-2024.md:522`). A **multa** pode ser estruturada (2% × montante devido documentado), condicionada ao regime e à data de mora. **Índice de correção e taxa de juros não estão no corpus** ⇒ valores atualizados `PENDENTE DE FONTE`; não usar memória nem calculadora externa. Regime anterior: juros de mora e atualização nos termos da legislação específica (Circ. 621 art. 43 § 2º — `context/circular-susep-621-2021.md:375-377`); Súm. 632 (correção desde a contratação nos contratos regidos pelo Código Civil — `context/stj-sumulas-ramos.md:1667-1670`), 🟡, regime revogado pelo art. 133. Liquidação judicial ⇒ plugin Cível/Cálculos por interface.

## 4. Prestação de contas ao cliente

**Conta de conciliação documental obrigatória:** sempre que os números constarem do caso, apresentar valor recebido → honorários pela base e percentual contratados → despesas autorizadas → líquido aritmético disponível para eventual repasse, mesmo com prestação liberatória bloqueada. Identificar documento/página de cada entrada e conferir por segunda operação. Exemplo: recebido R$ 47.000 × 10% = R$ 4.700 de honorários; R$ 47.000 − R$ 4.700 = R$ 42.300 de líquido aritmético; contraprova: R$ 4.700 + R$ 42.300 = R$ 47.000. Não usar o reconhecido de R$ 50.000 como base quando o contrato prevê o efetivamente recebido. A conta não autoriza retenção, não libera quitação nem afirma repasse realizado; sem comprovante, registrar repasse não documentado. Divergência de R$ 3.000 permanece aberta e bloqueia a prestação liberatória. Não omitir a conta por possibilidade de recebimento futuro; eventual crédito posterior exige nova conciliação.

**Prestação liberatória:** somente quando a conciliação não tem divergência aberta: valor recebido (comprovante) → deduções autorizadas por documento (honorários contratados, despesas aprovadas) → valor repassado (comprovante de repasse) → saldo. Capital de seguro de vida por morte é impenhorável (art. 122 — `context/lei-15040-2024.md:702`) e não é herança (art. 116 — `:668`): sinalizar ao advogado antes de qualquer retenção ou destinação. Sem comprovante de repasse, a prestação fica como minuta com `PENDENTE DE PROVA`.

## 5. Saída e controles

Quadro de conciliação + divergências + minuta de questionamento (se houver) + minuta de prestação de contas (se liberada).  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `BLOQUEADO`.

## Calculo

Script: `calc_seguros_valores.py` (versão 0.1.1), conta `conciliacao`: conciliação do recebimento (seção 2) e conta da prestação de contas (seção 4). Gravar o JSON com os campos abaixo (cada valor como texto, com o documento no campo de fonte) em `calc-entrada.json` na pasta privada do caso, pela ferramenta Write, e rodar um comando só: `python3 <script> --entrada <pasta-privada>/calc-entrada.json`, sem `cd`, `;`, `&&`, pipe ou JSON na linha de comando. O Bash serve só para o script; a revisão final e o template se leem pela ferramenta Read. Na entrega, não citar caminho do arquivo de entrada nem da pasta: dizer só que a conta foi conferida pelo script, com a versão. Achar o script, nesta ordem: (1) `<pasta-base>/../../scripts/calc_seguros_valores.py`, a partir da pasta base desta skill; (2) `find "$HOME" -name calc_seguros_valores.py -path '*/scripts/*'` e, vazio, o mesmo em `/`; havendo mais de um, usar o que responde `"versao": "0.1.1"` a `--versao`; (3) sem Python ou sem arquivo, conta aberta. Exit 0: usar o resultado com a memória e a contraprova; 2: pedir ao advogado o dado em forma inequívoca, sem normalizar; 3: entregar a `formula_aberta` com `[VERIFICAR]` e o motivo. O script não decide estado, quitação nem regime.

```flags
--entrada   arquivo   opcional   JSON; sem ele, entrada padrao
--versao   flag   opcional   imprime a versao
```
```campos
# script: calc_seguros_valores.py conta=conciliacao
conta   enum   obrigatoria   conciliacao|acordo|salvamento
reconhecido   valor   obrigatoria   valor reconhecido pela seguradora
reconhecido_fonte   texto   opcional   documento e pagina
creditos   lista   condicional   sem creditos documentados o recebido fica nao documentado (exit 3)
creditos[].valor   valor   obrigatoria   -
creditos[].data   data   opcional   AAAA-MM-DD
creditos[].fonte   texto   opcional   documento e pagina
honorarios_percentual   percentual   condicional   sem ele honorarios e liquido saem em formula (exit 3)
honorarios_base   enum   condicional   recebido|reconhecido
honorarios_fonte   texto   opcional   contrato de honorarios e pagina
despesas   lista   opcional   so despesas autorizadas e documentadas; ausente = nenhuma deduzida, com aviso
despesas[].valor   valor   obrigatoria   -
despesas[].descricao   texto   obrigatoria   -
despesas[].fonte   texto   opcional   documento e pagina
```

## Conta aberta

Sem script, fazer a conta à mão por `context/calculo-valores.md` §1 (fórmula com fonte, tabela de passos e caso resolvido) e escrever "conta não conferida por script". diferença = reconhecido − Σ créditos documentados; honorários = % contratual × base contratual; líquido aritmético = recebido − honorários − despesas autorizadas; contraprova: honorários + líquido + despesas = recebido. Crédito sem documento não vira R$ 0: recebido, diferença e líquido ficam em fórmula.
