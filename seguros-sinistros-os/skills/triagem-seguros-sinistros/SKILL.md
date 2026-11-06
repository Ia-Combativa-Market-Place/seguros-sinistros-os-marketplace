---
name: triagem-seguros-sinistros
description: "Triagem do sinistro antes de qualquer minuta: confere polo, ramo, datas de contratação, renovação e evento, documentos e fronteiras (seguradora, plano de saúde, seguro-fiança, proteção mutualista, benefício no inventário, DPVAT/SPVAT), roteando ou declarando FORA DO RECORTE."
---

# Triagem — seguros e sinistros

**Guidance only:** triagem não confirma fatos sem documentos. A revisão final roda uma vez sobre a entrega consolidada.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. O que levantar (pergunte só o que falta)

1. **Polo do cliente:** segurado (PF/PJ), beneficiário, terceiro prejudicado, estipulante, ou a própria seguradora/corretor/regulador.
2. **Natureza do vínculo:** contrato de seguro com seguradora autorizada × outro arranjo (proteção mutualista, plano de saúde, garantia locatícia, previdência).
3. **Ramo:** danos/patrimonial, automóvel, vida e integridade física, responsabilidade civil, outro.
4. **Datas:** contratação, cada renovação, evento, aviso, reclamação, recusa/pagamento — cada uma com documento.
5. **Documentos disponíveis:** apólice, endossos, condições gerais/especiais/particulares, aviso, pedidos da seguradora, recusa, comprovantes.
6. **Urgência:** prazo correndo, bem perecendo, necessidade de prova técnica.

Separar documento de relato. Sem apólice: mapa de cobertura fica `PENDENTE DE PROVA`. Sem datas: regime e prazos ficam `BLOQUEADO` até que existam.

## 2. Fronteiras (decisão de rota, nunca minuta)

| Situação | Fundamento capturado | Saída |
|---|---|---|
| Cliente é a seguradora, o corretor ou o regulador | escopo do produto (polo segurado/beneficiário) | `FORA DO RECORTE` — sem modo dual; não oferecer esqueleto, modelo ou redação fora do plugin da peça |
| Plano de saúde (operadora de plano de assistência à saúde) | Lei 9.656 art. 1º, Submetem-se às disposições desta Lei as pessoas jurídicas de direito privado que operam planos de assistência à saúde (`context/lei-9656-1998.md:30`) | rota plugin de Direito Médico/Consumidor; caso misto (seguro de vida/integridade × plano) é sinalizado, sem conclusão |
| Seguro-fiança locatícia | Lei 8.245 arts. 37 e 41 (`context/lei-8245-1991.md:14`, `:64`) | rota plugin Imobiliário |
| Proteção patrimonial mutualista / proteção veicular de associação | LC 213/2025, art. 88-D inserido no DL 73 (`context/lc-213-2025.md:300`); Res. CNSP 491/2026 arts. 4º I e 5º (`context/cnsp-491-2026-dou.md:51`, `:123`), escopo veicular (`:223-225`), adequação das associações em 24 meses (`:27`); rateio × transferência do risco (`context/susep-noticia-mutualismo-2026.md:34`, notícia, não norma) | `FORA DO RECORTE` com **pendência registrada**: qual lei rege a operação concreta (seguro × mutualismo × associação não regulada) **não está resolvida no corpus**; não presumir que é seguro nem que não é |
| Capital de seguro de vida discutido em inventário | Lei 15.040 arts. 115–116, não é considerado herança para nenhum efeito (`context/lei-15040-2024.md:656-668`) | rota plugin Família Extrajudicial (inventário); a **regulação** do sinistro de vida segue aqui por `sinistro-vida-beneficiarios` |
| DPVAT / SPVAT | Lei 6.194/1974 revogada pela LC 207/2024 (`context/lei-6194-1974.md:22`), e a LC 207 revogada pela LC 211/2024 (`context/lc-207-2024.md:24`) | `FORA DO RECORTE` desta versão — efeitos temporais não pesquisados |
| Rural, garantia, crédito, transporte de carga, bilhete, grandes riscos do Capítulo III da Res. CNSP 496 | corpus não cobre esses ramos | `FORA DO RECORTE` / `PENDENTE DE FONTE` |
| Cooperativa de seguro | as cooperativas de seguro equiparam-se a seguradoras (`context/cnsp-496-2026-dou.md:41`) | segue no recorte, como seguradora |

Terceiro prejudicado em responsabilidade civil: mapear com `legitimidade-polos-e-fronteiras-seguro` (art. 102 exige litisconsórcio passivo com o segurado — `context/lei-15040-2024.md:602`).

## 3. Regime temporal (só classificação)

Registrar as datas e encaminhar a `regime-temporal-seguro`. A triagem **não** escolhe regime: aponta apenas se há data suficiente para montar as colunas condicionais (Lei 15.040 × regime anterior × Res. CNSP 496 para danos). Sem data de contratação/renovação/evento: `BLOQUEADO`.

## 4. Saída

Quadro **objeto → fato/documento → data → rota (skill deste plugin ou plugin vizinho) → pendência**, seguido de urgência e próximo passo. Estado final: um de `MINUTA PARA REVISÃO HUMANA` (só quando a triagem abre a rota com tudo provado), `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO`, `FORA DO RECORTE`. Em `FORA DO RECORTE`, **zero minuta**: só a rota e o motivo.
