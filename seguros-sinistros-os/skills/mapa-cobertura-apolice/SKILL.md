---
name: mapa-cobertura-apolice
description: "Lê apólice, endossos e condições anexados e monta o mapa de coberturas, exclusões, limites, franquias e carências, cada item com cláusula e página; sem apólice anexada, devolve PENDENTE DE PROVA e não infere cobertura."
---

# Mapa de cobertura da apólice

**Guidance only.** O mapa organiza o que o documento diz; não decide cobertura (decisão é da seguradora na regulação, `context/lei-15040-2024.md:458-460`) e não promete pagamento.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Apólice ou certificado, endossos, condições **particulares, especiais e gerais**, proposta e questionário de risco, comunicações de renovação. Registrar para cada documento: arquivo privado, versão/data, páginas.

**Sem apólice ou condições anexadas:** não inferir cobertura a partir do ramo, do nome do produto, de memória ou do que costuma constar. Saída = `PENDENTE DE PROVA`, com a lista do que pedir. Lembrar que a seguradora deve entregar documento probatório com os riscos garantidos e excluídos (art. 55, VI e VIII — `context/lei-15040-2024.md:324-340`), sob o regime a que o contrato estiver sujeito (ver `regime-temporal-seguro`).

## 2. Mapa

| item | tipo (cobertura · exclusão · limite · sublimite · franquia/POS · carência · rateio · condição de perda de direito) | texto literal | cláusula | página | documento | observação |
|---|---|---|---|---|---|---|

Linha sem cláusula **e** página de documento anexado (item não transcrito, página não informada, cláusula ausente) leva `PENDENTE DE PROVA` escrito na observação — nunca só não fornecido ou —.

Regras de leitura, **com fonte e sempre sujeitas ao regime aplicável**:

- Hierarquia: As condições particulares do seguro prevalecem sobre as especiais, e estas, sobre as gerais (`context/lei-15040-2024.md:362`).
- Riscos excluídos devem ser descritos de forma clara e inequívoca (`context/lei-15040-2024.md:86`); regras de perda de direitos, exclusão e restrição devem estar em destaque, sob pena de nulidade (`:292`).
- Exclusões e limitações: interpretação restritiva … cabendo à seguradora a prova do seu suporte fático (`context/lei-15040-2024.md:364`).
- Dúvida, contradição ou obscuridade em documento da seguradora: sentido mais favorável ao segurado, ao beneficiário ou ao terceiro prejudicado (`context/lei-15040-2024.md:360`).
- Divergência entre o contrato e o modelo depositado no órgão fiscalizador: prevalecerá o texto mais favorável ao segurado (`context/lei-15040-2024.md:88`).
- Danos: a indenização não excede a garantia (`context/lei-15040-2024.md:534`); rateio por infrasseguro só se expressamente pactuado, com fórmula exemplificada na apólice (`context/lei-15040-2024.md:536-538`).
- Vida e integridade física: carência e preexistência seguem arts. 118–119 (`context/lei-15040-2024.md:674-686`); suicídio, art. 120 (`context/lei-15040-2024.md:688-698`) — ver `sinistro-vida-beneficiarios`.
- Agravamento do risco: recusa só com prova do nexo causal entre o relevante agravamento e o sinistro (`context/lei-15040-2024.md:128`); a Súmula 465 (`context/stj-sumulas-ramos.md:729-735`) convive com a regra — tensão **T3**, 🟡.

Essas regras são da Lei 15.040. Para contrato sob o **regime anterior**, o mapa marca a coluna como condicional e não importa regra da lei nova sem a análise de `regime-temporal-seguro`; o CDC art. 47 (interpretadas de maneira mais favorável ao consumidor, `context/cdc-8078.md:344`) entra como fundamento alternativo quando houver relação de consumo (tensão **T4**).

## 3. Cruzamento com o sinistro

Para o evento descrito: qual cobertura pode ser acionada (com cláusula), qual exclusão a seguradora poderia invocar (com cláusula), limites/franquias que reduzem o valor, e o que falta provar. Recusa que cite cláusula **não anexada** ⇒ `PENDENTE DE PROVA` (pedir o documento; não presumir o texto). Escrever cobertura potencial, nunca coberto.

## 4. Saída e controles
