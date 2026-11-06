---
name: legitimidade-polos-e-fronteiras-seguro
description: "Mapeia quem é quem no seguro — segurado, beneficiário, terceiro prejudicado, estipulante, corretor, cosseguradora — e o que cada um pode exigir, com fonte local; seguro coletivo de vida e legitimidade controvertida ficam PENDENTE DE FONTE quando o corpus não sustenta conclusão."
---

# Legitimidade, polos e fronteiras do seguro

**Guidance only.** Mapa de posições com fonte; não é parecer sobre legitimidade processual nem decisão de quem recebe. Regras da Lei 15.040 valem sob a hipótese de regência dela (ver `regime-temporal-seguro`).

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada

Apólice/certificado, proposta ou termo de adesão, indicação de beneficiários (e alterações), documentos do estipulante (contrato coletivo), corretor, cosseguro, partes do evento (inclusive terceiros prejudicados), relação com o cliente.

## 2. Mapa de posições

| Posição | Quem é no caso (com documento) | O que a fonte prevê | Localizador |
|---|---|---|---|
| Segurado | | titular do interesse garantido; deveres no sinistro | `context/lei-15040-2024.md:36`, `:396-412` |
| Beneficiário | | identificado por lei, por ato de vontade anterior à ocorrência do sinistro ou pela titularidade do interesse garantido | `context/lei-15040-2024.md:174` |
| Estipulante (seguro em favor de terceiro) | | cumpre obrigações do contrato; pode substituir processualmente o segurado/beneficiário em favor exclusivo destes; assiste na execução | `context/lei-15040-2024.md:188-192` |
| Estipulante de seguro coletivo | | definição; vínculo anterior e não securitário com o grupo; representa segurados e beneficiários e responde por atos e omissões; adesão preenchida pessoalmente para valerem as defesas da seguradora | `context/lei-15040-2024.md:194-204` |
| Corretor | | entrega de documentos ao destinatário em até 5 dias úteis; representa o proponente na formação | `context/lei-15040-2024.md:244`, `context/lei-15040-2024.md:258` |
| Representantes e prepostos da seguradora | | vinculam a seguradora quanto a atos e omissões | `context/lei-15040-2024.md:242`; Res. CNSP 496 art. 44 (`context/cnsp-496-2026-dou.md:427`) |
| Cosseguradora líder | | administra e substitui as demais em juízo; sem solidariedade salvo previsão | `context/lei-15040-2024.md:218-226` |
| Terceiro prejudicado (RC) | | ação contra a seguradora desde que em litisconsórcio passivo com o segurado; litisconsórcio dispensado se o segurado não tem domicílio no Brasil | `context/lei-15040-2024.md:602-604` |
| Segurado demandado por terceiro (RC) | | deve cientificar a seguradora; pode chamá-la na condição de litisconsorte, sem responsabilidade solidária | `context/lei-15040-2024.md:598-600` |


**Julgados incorporados:** C03 e C04 em `context/jurisprudencia-verificada.md` permitem responder, respectivamente, sobre alteração de beneficiário vedada por acordo e distinção entre segurada principal e mero terceiro no caso histórico. Nesses pontos delimitados, não marcar falta de fonte só por ser coletivo. Não estender ao Tema 1.112, dever geral de informar ou outra controvérsia coletiva: L5 permanece. Exigir prova para aplicar os fatos a peça concreta; não contar prazo sem datas.

## 3. Pontos de tensão (declarar, não resolver)

- **Terceiro × seguradora (RC):** Súmula 529 (`context/stj-sumulas-ramos.md:826-831`) e art. 102 apontam no mesmo sentido (sem ação direta e exclusiva); a Súmula 537 fala em condenação direta e solidariamente da seguradora denunciada (`:952-958`), enquanto o art. 101 § ún. diz sem responsabilidade solidária (`context/lei-15040-2024.md:600`) — tensão **T2**, 🟡.
- **Vida coletivo:** a JT 232, tese 1, registra que o dever de informar nas adesões cabe exclusivamente ao estipulante (Tema 1.112, `context/stj-jurisprudencia-em-teses.md:1119-1126`) — tese anterior à Lei 15.040, sem a página do tema capturada (L5). A leitura conjunta arts. 30–32 × 113–115 × Tema 1.112 **não foi feita no corpus** ⇒ fora dos pontos específicos C03/C04 incorporados acima, qualquer conclusão de legitimidade ou responsabilidade em seguro **coletivo** de vida sai `PENDENTE DE FONTE`.
- **Beneficiário × herdeiros:** capital por morte não é considerado herança para nenhum efeito (`context/lei-15040-2024.md:668`); ordem supletiva do art. 115 (`:656-666`) — disputa de partilha vai ao plugin de Família Extrajudicial; aqui só o direito frente à seguradora.
- **Prazo por polo:** 1 ano para o segurado (da ciência da recusa) × 3 anos para beneficiário/terceiro (da ciência do respectivo fato gerador) sob a lei nova (`context/lei-15040-2024.md:734-736`) — por isso o polo precisa estar provado antes de qualquer contagem (ver `briefing-cobranca-indenizacao-securitaria`).

## 4. Fronteiras

Seguradora como cliente, plano de saúde, fiança, mutualismo, DPVAT/SPVAT: seguir `triagem-seguros-sinistros` (`FORA DO RECORTE` com rota).

## 5. Saída e controles
