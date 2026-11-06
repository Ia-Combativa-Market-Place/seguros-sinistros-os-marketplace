---
name: analise-recusa-sinistro
description: "Analisa a recusa total ou parcial da seguradora contra a apólice e o dossiê: matriz fundamento invocado × prova × resposta possível, com fontes locais e alternativas justificadas, sem afirmar procedência; cláusula citada e não anexada fica PENDENTE DE PROVA."
---

# Análise da recusa do sinistro

**Guidance only.** A matriz mostra caminhos e riscos; não prevê resultado nem afirma que a recusa é ilegal ou que o cliente vai receber.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

**Localizadores:** C05 `context/jurisprudencia-verificada.md:53`; C06 `context/jurisprudencia-verificada.md:63`; C09 `context/jurisprudencia-verificada.md:93`.

**Fato negativo ou já realizado:** toda frase que diz que algo não aconteceu, não foi entregue/recebido, ou que alguém já fez algo, tem documento na entrada que prove? Se não, reescrever como não consta no material / a confirmar. Conferir também minuta, cronologia, resumo e revisão; corrigir a frase no corpo, não só apontar a falta no crivo.

## 1. Entrada

Carta de recusa (íntegra, data, meio, assinatura), apólice e condições, dossiê e cronologia, relatório de regulação (se entregue), pedidos complementares e respostas.

## 2. Requisitos formais da recusa (sob a hipótese da Lei 15.040)

| Requisito | Fonte | Conferir no caso |
|---|---|---|
| Recusa expressa e motivada; sem inovar o fundamento depois, salvo fato antes desconhecido | art. 86 § 6º — `context/lei-15040-2024.md:506` | fundamentos da carta × fundamentos posteriores; manter a ressalva também na paráfrase e nos próximos passos: fatos anteriormente desconhecidos, conhecidos após a recusa |
| Dentro do prazo para se manifestar, sob pena de decair do direito de recusar | art. 86 caput — `context/lei-15040-2024.md:494` | ver `pedidos-complementares-regulacao` (tabela condicional; T5) |
| Entrega dos documentos da regulação que fundamentem a decisão (salvo sigilosos por lei ou danosos a terceiros) | art. 83 e § ún. — `context/lei-15040-2024.md:486-488` | pedir por escrito se não vieram |
| Relatório de regulação é documento comum às partes | art. 82 — `context/lei-15040-2024.md:484` | idem; na Res. 496, art. 30 (`context/cnsp-496-2026-dou.md:303`) |
| Regulação não implica reconhecimento de obrigação | art. 85 — `context/lei-15040-2024.md:492` | não tratar pedido de documentos como aceite |

Tensão **T1**: a JT 232, tese 7 (`context/stj-jurisprudencia-em-teses.md:1235-1240`), anterior à lei, afirma que o Judiciário não pode impor a entrega de todos os elementos da regulação; os arts. 82–83 hoje preveem relatório comum e entrega dos documentos da recusa. Declarar 🟡.

Regime anterior (danos): comunicação formal com justificativa (Circ. 621 art. 46 — `context/circular-susep-621-2021.md:387-389`, L4).

## 3. Matriz fundamento × prova × resposta

| Fundamento invocado | Quem prova o quê (fonte) | Prova disponível | Respostas possíveis (alternativas) | Risco |
|---|---|---|---|---|

Âncoras de ônus e interpretação:
- Exclusões e limitações: interpretação restritiva … cabendo à seguradora a prova do seu suporte fático (art. 59 — `context/lei-15040-2024.md:364`).
- Lesão ao interesse: apresentados indícios pelo interessado, cabe à seguradora provar que a lesão não existiu ou que não foi … consequência dos riscos predeterminados (art. 74 — `context/lei-15040-2024.md:450`).
- Agravamento: recusa só se a seguradora provar o nexo entre relevante agravamento e sinistro (art. 16 — `context/lei-15040-2024.md:128`); Súm. 465 (`context/stj-sumulas-ramos.md:729-735`) — T3 🟡.
- Separar agravamento intencional e relevante (art. 13) do descumprimento culposo do **dever de comunicar** o agravamento conhecido (art. 14 caput e § 4º — `context/lei-15040-2024.md:116`, `:124`). Neste último, o segurado paga a diferença de prêmio apurada; não fará jus à garantia se ela for tecnicamente impossível **ou** se o fato corresponder a tipo de risco que não seja normalmente subscrito pela seguradora. Não resumir como sanção por agravamento culposo nem omitir a segunda hipótese; manter a prova do nexo do art. 16 na análise do sinistro.
- Informação na contratação: descumprimento **doloso** importa perda da garantia; culposo reduz proporcionalmente (art. 44 §§ 1º–2º — `context/lei-15040-2024.md:274-276`), ressalvado o § 3º: diante dos fatos não revelados, garantia tecnicamente impossível ou interesse/risco não normalmente subscrito pela seguradora extingue o contrato, sem prejuízo do ressarcimento das despesas efetuadas pela seguradora (`context/lei-15040-2024.md:278`); dever da seguradora de alertar sobre as informações relevantes (art. 46 — `:282`).
- Aviso/colaboração: sanções graduadas por dolo/culpa (art. 66 §§ 1º–2º); o § 3º só as afasta quanto aos deveres dos incisos II e III e se o interessado provar que a seguradora tomou ciência oportunamente do sinistro e das informações por outros meios (`context/lei-15040-2024.md:404-408`).
- Mora no prêmio — separar a parcela: **prestação única ou 1ª parcela** resolve de pleno direito, salvo convenção, uso ou costume em contrário (art. 20 caput — `context/lei-15040-2024.md:144`); **demais parcelas**: suspensão só após notificação com prazo não inferior a 15 dias (art. 20 § 1º — `context/lei-15040-2024.md:146`) e resolução só com notificação prévia, nunca antes de 30 dias da suspensão (art. 21 — `context/lei-15040-2024.md:152`); Súm. 616 (`context/stj-sumulas-ramos.md:1227-1233`) 🟡. Sem saber qual parcela ⇒ `PENDENTE DE PROVA`.
- Dúvida em documento da seguradora: interpretação mais favorável ao segurado (art. 57 — `context/lei-15040-2024.md:360`); relação de consumo: CDC art. 47 (`context/cdc-8078.md:344`) — T4.
- Vida/integridade: carência, preexistência, suicídio, causas não excludentes (arts. 118–121 — `context/lei-15040-2024.md:674-700`); ver `sinistro-vida-beneficiarios`.

Para cada linha, oferecer **pelo menos duas respostas** (ex.: impugnar o fato; impugnar a cláusula; aceitar parcialmente e discutir valor) com o que cada uma exige de prova. Súmulas e teses sempre com 🟡 de atualidade (compilações anteriores à vigência declarada da lei — L1, L6).

## 4. Travas

- Cláusula, laudo ou outro documento citado na recusa como fundamento e **não anexado** ⇒ `PENDENTE DE PROVA`, ainda que a matriz e a lista de prova contrária sejam entregues: o confronto do fundamento é a análise pedida. Pedir o texto, não presumir.
- Não afirmar recusa ilegal, procedência, o cliente tem direito garantido.
- Regime em aberto ⇒ a matriz traz a coluna da Lei 15.040 e a do regime anterior quando o fundamento mudar entre elas (ver `regime-temporal-seguro`).
- **Prescrição por polo, sob hipótese da lei nova:** segurado: art. 126 II, 1 ano contado da ciência da recepção da recusa expressa e motivada; beneficiários ou terceiros prejudicados: III, 3 anos da ciência do respectivo fato gerador (`context/lei-15040-2024.md:734-736`). Identificar polo e documento da ciência, sem afirmar regime do caso (T7); regime/evento sem prova ⇒ BLOQUEADO.

## 5. Saída e controles

Requisitos formais + matriz + documentos a pedir + próximos passos (`reconsideracao-e-ouvidoria-seguro`, `proposta-de-acordo-sinistro`, `briefing-cobranca-indenizacao-securitaria`).  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `BLOQUEADO`.
