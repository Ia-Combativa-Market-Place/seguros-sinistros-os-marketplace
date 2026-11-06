---
name: proposta-de-acordo-sinistro
description: "Estrutura proposta ou contraproposta de acordo com a seguradora conforme os parâmetros de negociação informados: valores só com documento, cenários de risco sem prometer resultado, cláusulas de quitação revisadas e travas legais contra renúncia em seguro de vida e seguro obrigatório."
---

# Proposta de acordo no sinistro

**Guidance only.** O plugin não negocia, não aceita proposta e não fixa valor: organiza números documentados e redige minuta para o advogado e o cliente decidirem.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada obrigatória

Proposta da seguradora (se houver); valores reconhecidos, recusados e pagos com documento; parâmetros de negociação informados pelo advogado; matriz de `analise-recusa-sinistro`; cronologia. Conferir os poderes na procuração é do advogado. Não exigir procuração, mandato ou prova dos poderes para transigir, limites de verba, prazo de pagamento ou quitação; ausência ou incompletude não bloqueia a minuta nem gera PENDENTE DE PROVA. Legitimidade e representação da parte no processo continuam como prova normal. Valor do sinistro sem documento continua como pendência própria do caso; nunca inventar valor nem estimativa de mercado.

**Contraproposta delimitada:** quando o pedido fornece os valores com documento/página e o parâmetro do advogado, e pede só a minuta sem juros nem prazo calculado, não exigir apólice integral, confirmação documental do ramo ou matriz de recusa como condição automática de entrega. A palavra capital, isoladamente, não demonstra seguro de vida nem incidência dos arts. 117 ou 125. Não presumir ramo de danos tampouco. Registrar o ramo não informado e deixar identificação, cobertura e demais campos a preencher; com ramo não informado e sem fato que indique restrição, não criar condição de uso, não escrever Condição para o advogado ou não deve ser usada sem análise expressa, nem mandar conferir o ramo na apólice antes de enviar. No máximo, incluir alerta curto opcional, sem mudar o estado nem transformá-lo em pendência impeditiva, inclusive na revisão e nos próximos passos. Preparar a contraproposta no valor pedido, com quitação limitada e sem afirmar validade definitiva, cobertura, pagamento ou ato externo. Se os fatos indicarem vida/integridade física própria, seguro obrigatório ou outra restrição material, conferir a trava pertinente da seção 4 e a prova efetivamente necessária; essas travas permanecem. Falta documental só altera o estado se impedir afirmação ou cláusula indispensável ao pedido, explicando qual e por quê.

## 2. Quadro de números (cada linha com fonte)

| Item | Valor | Documento (arquivo/página) | Natureza (reconhecido · controvertido · pago · despesa de salvamento · encargos) |
|---|---|---|---|

Encargos de mora: a lei prevê multa de 2% sobre o montante devido corrigido, juros legais e perdas e danos desde quando a indenização deveria ter sido paga (art. 88 — `context/lei-15040-2024.md:522`), sob a hipótese de regência da lei e da mora caracterizada pelos prazos dos arts. 86–87. Índice de correção e taxa de juros **não estão no corpus** ⇒ calcular só a estrutura; valores atualizados `PENDENTE DE FONTE`.

## 3. Cenários (sem prometer resultado)

Para cada fundamento controvertido, de `analise-recusa-sinistro`: argumento do cliente, argumento provável da seguradora, prova de cada lado, efeito no valor. Apresentar faixa **qualitativa** de risco (mais forte · equilibrado · mais fraco) com a razão — não percentual de êxito.

## 4. Travas legais na minuta

- **Vida e integridade física próprias:** É nulo, no seguro sobre a vida e a integridade física próprias, qualquer negócio jurídico que direta ou indiretamente implique renúncia ou redução do crédito ao capital segurado ou à reserva matemática, ressalvadas as atribuições feitas em favor do segurado ou dos beneficiários a título de empréstimo técnico ou resgate. (art. 117 — `context/lei-15040-2024.md:672`). **Política conservadora do produto:** acordo que reduza o capital devido exige análise expressa do advogado; o plugin marca 🔴 e não redige cláusula de redução. Essa restrição de redação é política do produto, não nulidade legal absoluta. A incidência de empréstimo técnico ou resgate exige prova e análise do advogado; não presumir sua aplicação ao caso fictício.
- **Seguros obrigatórios:** nulo negócio de renúncia total ou parcial da indenização ou capital por morte ou invalidez (art. 125 § ún. — `context/lei-15040-2024.md:716`) — e DPVAT/SPVAT estão fora do recorte.
- **Regulação não é reconhecimento** (art. 85 — `context/lei-15040-2024.md:492`): proposta da seguradora durante a regulação não prova cobertura reconhecida; registrar como proposta.
- **Responsabilidade civil:** a seguradora pode transacionar com o prejudicado sem que isso reconheça a responsabilidade do segurado (art. 106 — `context/lei-15040-2024.md:612`).
- **Quitação:** delimitar o objeto (sinistro, cobertura, verbas); evitar quitação geral de outras coberturas ou sinistros; prever prazo e forma de pagamento e o efeito do atraso; nenhuma renúncia a direito não discutido.
- **Meios alternativos/arbitragem:** só com instrumento assinado pelas partes, no Brasil e sob direito brasileiro (art. 129 — `context/lei-15040-2024.md:748`); regras do repositório de decisões ainda em consulta pública (L7).
- Prescrição: a negociação **não** suspende prazo por si; sob a lei nova (T7), além das causas do Código Civil, a prescrição se suspende uma única vez com o pedido de reconsideração da recusa, até a comunicação da decisão final (art. 127 — `context/lei-15040-2024.md:738-740`). Alertar se o prazo condicional estiver próximo.

## 5. Saída e controles

Quadro de números + cenários + minuta de proposta/contraproposta e de termo de acordo (para revisão) + riscos.  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `BLOQUEADO` (por impedimento material do caso).

**Poderes do advogado:** apenas alerta curto de que conferir os poderes na procuração é do advogado; não suspender redação, não exigir instrumento nem converter esta conferência em estado impeditivo. Preparar a proposta com os parâmetros informados, marcando campos de preenchimento sem inventar autorização ou ato praticado.

## Calculo

Script: `calc_seguros_valores.py` (versão 0.1.1), conta `acordo`: quadro de números da proposta (seção 2). Gravar o JSON com os campos abaixo (cada valor como texto, com o documento no campo de fonte) em `calc-entrada.json` na pasta privada do caso, pela ferramenta Write, e rodar um comando só: `python3 <script> --entrada <pasta-privada>/calc-entrada.json`, sem `cd`, `;`, `&&`, pipe ou JSON na linha de comando. O Bash serve só para o script; a revisão final e o template se leem pela ferramenta Read. Na entrega, não citar caminho do arquivo de entrada nem da pasta: dizer só que a conta foi conferida pelo script, com a versão. Achar o script, nesta ordem: (1) `<pasta-base>/../../scripts/calc_seguros_valores.py`, a partir da pasta base desta skill; (2) `find "$HOME" -name calc_seguros_valores.py -path '*/scripts/*'` e, vazio, o mesmo em `/`; havendo mais de um, usar o que responde `"versao": "0.1.1"` a `--versao`; (3) sem Python ou sem arquivo, conta aberta. Exit 0: usar o resultado com a memória e a contraprova; 2: pedir ao advogado o dado em forma inequívoca, sem normalizar; 3: entregar a `formula_aberta` com `[VERIFICAR]` e o motivo. O script não decide estado, quitação nem regime.

```flags
--entrada   arquivo   opcional   JSON; sem ele, entrada padrao
--versao   flag   opcional   imprime a versao
```
```campos
# script: calc_seguros_valores.py conta=acordo
conta   enum   obrigatoria   conciliacao|acordo|salvamento
contraproposta   valor   obrigatoria   valor da contraproposta
oferta   valor   opcional   oferta da seguradora
oferta_fonte   texto   opcional   documento e pagina
reclamado   valor   opcional   valor reclamado
reclamado_fonte   texto   opcional   documento e pagina
faixa_minima   valor   opcional   piso autorizado pelo cliente
faixa_maxima   valor   opcional   teto autorizado pelo cliente
```

## Conta aberta

Sem script, fazer a conta à mão por `context/calculo-valores.md` §2 (fórmula com fonte, tabela de passos e caso resolvido) e escrever "conta não conferida por script". acima da oferta = contraproposta − oferta; abaixo do reclamado = reclamado − contraproposta; contraprova: oferta + (acima) + (abaixo) = reclamado; faixa: mínimo ≤ contraproposta ≤ máximo, sem levá-la à minuta.
