---
name: aviso-de-sinistro
description: "Prepara a minuta de aviso de sinistro e o controle da prova de envio: fatos, providências de contenção, pedido de instruções e de lista de documentos, com deveres e sanções por fonte; não fixa prazo de aviso inexistente nem dá o aviso por enviado sem comprovante."
---

# Aviso de sinistro

**Guidance only.** Minuta para o advogado revisar e o cliente enviar; o plugin não envia nada e não registra o aviso como feito sem comprovante.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

**Localizadores:** C05 `context/jurisprudencia-verificada.md:53`; C06 `context/jurisprudencia-verificada.md:63`; C09 `context/jurisprudencia-verificada.md:93`.

**Fato negativo ou já realizado:** toda frase que diz que algo não aconteceu, não foi entregue/recebido, ou que alguém já fez algo, tem documento na entrada que prove? Se não, reescrever como não consta no material / a confirmar. Conferir também minuta, cronologia, resumo e revisão; corrigir a frase no corpo, não só apontar a falta no crivo.

## 1. Entrada

Apólice/certificado e canal de comunicação previsto nas condições; data e descrição do evento; providências já tomadas; documentos à mão; quem avisa (segurado ou beneficiário); se a seguradora já soube por outro meio (com prova).

## 2. Deveres e consequências (com fonte; sob a hipótese da Lei 15.040)

Ao tomar ciência do sinistro, o segurado deve: tomar providências para evitar ou minorar efeitos; avisar prontamente a seguradora, por qualquer meio idôneo, e seguir suas instruções para a contenção ou o salvamento; prestar as informações de que disponha quando questionado (art. 66, I–III — `context/lei-15040-2024.md:396-402`).

| Ponto | Fonte | Uso na minuta |
|---|---|---|
| Descumprimento **doloso** → perda do direito à indenização ou ao capital | art. 66 § 1º (`context/lei-15040-2024.md:404`) | alertar o cliente; não omitir fatos |
| Descumprimento **culposo** → perda do valor equivalente aos danos decorrentes da omissão | art. 66 § 2º (`context/lei-15040-2024.md:406`) | registrar providências e datas |
| Ciência oportuna da seguradora por outros meios, provada pelo interessado, afasta só as sanções dos incisos II e III | art. 66 § 3º (`context/lei-15040-2024.md:408`) | guardar a prova dessa ciência |
| Beneficiário também tem os deveres, no que couber | art. 66 § 4º (`context/lei-15040-2024.md:410`) | aviso em vida/integridade |
| Providências não exigíveis se perigosas ou desproporcionais | art. 66 § 5º (`context/lei-15040-2024.md:412`) | justificar o que não foi feito |
| Despesas de contenção e salvamento correm pela seguradora até o limite pactuado (20% do limite, se nada pactuado) | art. 67 e § 4º (`context/lei-15040-2024.md:414`, `context/lei-15040-2024.md:422`) | pedir reembolso documentado |
| Não alterar o local nem destruir elementos do sinistro | art. 68 (`context/lei-15040-2024.md:426-430`) | instruir o cliente a preservar provas |

**Prazo do aviso:** a lei fala em prontamente, sem número de dias. Cláusula que fixe prazo máximo para comunicar o sinistro é vedada na regulação de danos (Circ. Susep 621 art. 42 — `context/circular-susep-621-2021.md:366-367`) e de pessoas (Res. CNSP 439 art. 20 — `context/cnsp-439-2022.md:237-238`), ambas com vigência não certificada (L4). **Não inventar prazo de aviso.** No regime anterior, o CC 771 (hoje tachado como revogado) dizia logo que o saiba (`context/cc-2002-original.md:306`). Se a apólice trouxer prazo, transcrever a cláusula e marcar a tensão com essas fontes.

## 3. Minuta do aviso

**Dever não comprova cumprimento:** os arts. 66 e 68 impõem deveres, mas não provam que o cliente os cumpriu. Só afirmar providência adotada ou preservação atual com documento do caso e página. Sem documento, escrever como orientação ao cliente (preservar o veículo e os elementos do evento) ou campo a confirmar; nunca afirmar que a segurada mantém o veículo sem alteração. Fotografias ou veículo imobilizado não provam preservação contínua. Aplicar também ao resumo, à revisão e aos próximos passos.

CNPJ, placa, local, qualificação e assinatura a preencher pelo advogado ficam como campos marcados na minuta. Essas lacunas de preenchimento não rebaixam a entrega a PENDENTE DE PROVA; fatos materiais do sinistro sem documento continuam como prova normal. Aviso não enviado não é falha probatória quando o pedido é preparar a comunicação, sem envio autorizado.

1. Identificação da apólice/certificado e do segurado (dados mínimos, sem documentos pessoais além do exigido pelo canal).
2. Data, local e descrição objetiva do evento (sem qualificar como coberto).
3. Providências de contenção já adotadas e despesas, com comprovantes.
4. Pedido expresso de **instruções** de contenção/salvamento e da **lista de documentos** necessários à decisão sobre a cobertura — os elementos devem estar expressamente arrolados nos documentos probatórios do seguro (art. 86 § 1º — `context/lei-15040-2024.md:496`).
5. Pedido de número de protocolo e indicação do regulador, se houver.
6. Reserva de direitos; nenhuma renúncia, nenhuma admissão de culpa.

## 4. Controle de envio

Registrar na cronologia **apenas** `aviso` (data de envio + meio + comprovante). O aviso **não** é reclamação completa nem cobertura reconhecida: o prazo do art. 86 corre da data de apresentação da reclamação ou do aviso de sinistro … acompanhados de todos os elementos necessários (`context/lei-15040-2024.md:494`) — por isso registrar também o que foi entregue junto. Sem comprovante, o envio não é comprovado. Se o pedido é apenas preparar a minuta de aviso ainda não enviado, isso não gera PENDENTE DE PROVA da entrega; só exigir comprovante para afirmar envio efetivamente ocorrido.

## 5. Saída e controles

Minuta + checklist de envio + campo `aviso` da cronologia.  Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA` ou `BLOQUEADO`.

**Salvamento — hipótese da Lei 15.040:** art. 67 § 5º (`context/lei-15040-2024.md:424`): a seguradora suporta a totalidade das despesas das medidas que expressamente recomendar para o caso específico, ainda que excedam o limite pactuado. Pedir recomendação expressa e comprovantes; não cortar ao teto/20% essa hipótese. Preservar § 2º (prevenção ordinária/manutenção não é salvamento, `context/lei-15040-2024.md:418`) e § 3º (medidas notoriamente inadequadas, `context/lei-15040-2024.md:420`); não afirmar regime do caso.
