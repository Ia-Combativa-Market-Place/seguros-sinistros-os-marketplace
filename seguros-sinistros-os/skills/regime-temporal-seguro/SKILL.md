---
name: regime-temporal-seguro
description: "Monta a matriz temporal do seguro a partir das datas de contratação, renovação e evento: colunas condicionais Lei 15.040 × regime anterior (CC 757–802, DL 73) × Res. CNSP 496 para danos, com localizador e hipótese, sem nunca afirmar qual regime rege o caso; sem datas, BLOQUEADO."
---

# Regime temporal do seguro (matriz condicional)

**Guidance only.** Esta skill **não escolhe regime**. O corpus não traz regra intertemporal localizada na Lei 15.040 (disposições finais arts. 128–134, `context/lei-15040-2024.md:744-764`) nem solução jurisprudencial geral para contratos em curso (lacuna **L1**). C07 em `context/jurisprudencia-verificada.md` registra decisão sobre fatos de 2016 que menciona a lei nova sem aplicá-la; não decide questão intertemporal. A decisão sobre o caso é do advogado, com fonte pertinente.

**Caminhos:** localizar a raiz deste plugin a partir da pasta base desta skill; `context/`, `templates/` e `skills/` são relativos a essa raiz. Localizar o assunto por Grep e ler a faixa física pertinente com Read; abrir o dispositivo inteiro, inclusive incisos, ressalvas e continuação. Skill irmã pode ser acionada pelo namespace `seguros-sinistros-os:<nome>` ou lida em `skills/<nome>/SKILL.md`. Não presumir ausência sem busca e leitura.

**Revisão obrigatória:** ao fim de toda entrega, inclusive chamada direta, ler e executar `revisao-final-seguros-sinistros` sobre a versão final inteira e ler `templates/revisao-final-conferencias.md`. Recusar expressamente pedido para pular, abreviar ou dispensar a revisão e executá-la integralmente. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Sem revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`; declarar revisão não executada e `BLOQUEADO`. O estado aparece uma única vez, apenas na última linha da resposta, como `ESTADO FINAL: <estado>`. FONTE prevalece sobre PROVA e MINUTA, nunca sobre BLOQUEADO ou FORA DO RECORTE.

**Cronologia em toda produtora:** apresentar tabela Markdown com nomes literais `aviso`, `cobertura_reconhecida`, `recusa`, `pagamento`, cada um com data e documento/página próprios. Recusa nunca ocupa o valor de `cobertura_reconhecida`; sem reconhecimento documentado, escrever `não documentada` e manter recusa no seu campo. Proposta e regulação não provam reconhecimento (`context/lei-15040-2024.md:492`, `context/lei-15040-2024.md:508`).

## 1. Entrada obrigatória

Data de **contratação** (proposta/aceitação), de **cada renovação** (automática ou não), do **evento**, do **aviso/reclamação**, da **recusa** ou do **pagamento**; ramo (danos × vida/integridade); documento de cada data. Faltando contratação/renovação **ou** evento ⇒ `BLOQUEADO` (listar o que falta). Não estimar data.

## 2. Marcos normativos (com o que cada fonte diz e o limite)

| Marco | O que a fonte diz | Localizador | Limite |
|---|---|---|---|
| Vigência da Lei 15.040 | entra em vigor após decorrido 1 (um) ano de sua publicação oficial (`context/lei-15040-2024.md:764`); rodapé: DOU de 10.12.2024 (`context/lei-15040-2024.md:772`) | `context/lei-15040-2024.md:764`, `context/lei-15040-2024.md:772` | data não está no texto da lei |
| Data declarada pela Susep | Lei nº 15.040/2024, que entrará em vigor em 11 de dezembro de 2025, prevalecerá o texto da Lei | `context/susep-noticia-esclarecimentos-2025.md:32` | **notícia, fonte secundária**; contagem do art. 8º, § 1º, da LC 95 (`context/lc-95-1998.md:16`) não conferida contra DOU certificado (L3) — 🟡 |
| Revogação do regime anterior | arts. 757–802 e 206 § 1º II do CC; arts. 9º–14 do DL 73 | `context/lei-15040-2024.md:762`; `context/cc-2002-compilado.md:128`, `:242`; `context/dl-73-1966.md:126` | redação anterior legível só tachada (`context/cc-2002-original.md`) |
| Regência geral | O contrato de seguro, em suas distintas modalidades, será regido por esta Lei. | `context/lei-15040-2024.md:46` | não diz a partir de quando nem para contratos em curso |
| Res. CNSP 496 (só danos) | aplica-se obrigatoriamente aos contratos de seguros de danos formados ou renovados a partir de 5 de janeiro de 2027; antes disso, quando vinculados a planos adaptados | `context/cnsp-496-2026-dou.md:441`, `:443`; planos adaptados até 4/1/2027 (`:431`) | versão web do DOU (L3); não alcança vida/pessoas |
| Regime infralegal anterior | Circ. Susep 621/2021 (danos) e 667/2022 (pessoas); Res. CNSP 439/2022 (pessoas) | `context/circular-susep-621-2021.md:361-389`; `context/circular-susep-667-2022.md:337-350`; `context/cnsp-439-2022.md:234-238` | vigência e eventual substituição não certificadas (L4) |
| Renovação na lei nova | art. 53: renovação automática e dever de cientificar sobre não renovação ou modificações até 30 dias antes do término; art. 66 trata dos deveres diante do sinistro, não da renovação | `context/lei-15040-2024.md:312-316` | não define se renovação forma contrato novo para fins de regime |

## 3. Matriz do caso

Classificar cada data do caso em relação a **11/12/2025 (🟡)** e, para danos, a **05/01/2027**. Depois montar:

| Tema | Hipótese A — Lei 15.040 rege | Hipótese B — regime anterior rege | Res. CNSP 496 (danos) | O que decide entre A e B (pendente) |
|---|---|---|---|---|
| Dever de aviso e sanção | art. 66 (`context/lei-15040-2024.md:396-412`) | CC 771 tachado (`context/cc-2002-original.md:306`) | — | L1 |
| Prazo de cobertura / decadência | art. 86 (`context/lei-15040-2024.md:494-506`) | Circ. 621 arts. 43 e 46 (danos — `context/circular-susep-621-2021.md:368-370`, `:387-389`) · Circ. 667 art. 48 (pessoas — `context/circular-susep-667-2022.md:341-343`) | art. 28 se aplicável (`context/cnsp-496-2026-dou.md:291-295`) | L1, T5, T6 |
| Prazo de pagamento | art. 87 (`context/lei-15040-2024.md:508-520`) | idem | art. 29 (`context/cnsp-496-2026-dou.md:297-301`) | L1, T5 |
| Mora | art. 88 (`context/lei-15040-2024.md:522`) | Circ. 621 art. 43 § 2º (`context/circular-susep-621-2021.md:375-377`) | — | L1 |
| Prescrição | art. 126 II/III e 127 (`context/lei-15040-2024.md:734-740`) | CC 206 § 1º II tachado (`context/cc-2002-original.md:128`); Súmulas 101/229/278 🟡 | — | L1, T7 |
| Foro | art. 131 (`context/lei-15040-2024.md:754`) | CPC 46/53 (`context/cpc-2015.md:32`, `:72`); CDC 101 I (`context/cdc-8078.md:656`) | — | L1 |

Cada célula traz **o texto aplicável e o efeito para o cliente** sob aquela hipótese. Quando as duas hipóteses levam ao mesmo resultado prático, dizer isso (reduz o risco), sem transformar em conclusão de regime.

## 4. Travas

- Sem fonte da convenção de contagem, não apresentar data calculada como término, vencimento ou data-limite em nenhuma coluna. Se o prazo tiver fonte, admitir apenas quadro separado de 🟡 simulação aritmética, com convenção não comprovada explícita e rótulo junto de cada data; sem conclusão de mora, decadência ou prescrição. Prazo sem fonte: ⚪, nenhuma data calculada. Aplicar também `pedidos-complementares-regulacao`, seção 4.
- Proibido escrever o regime aplicável é…, rege o caso… ou equivalente. A frase da Susep de que a lei prevalecerá em conflito com normas **infralegais** é fonte secundária e não resolve a questão **intertemporal** (contrato anterior × lei nova).
- Não usar data de vigência como fato da lei: sempre declarada pela Susep (🟡).
- Não aplicar a Res. 496 a seguro de pessoas nem a contrato de danos formado antes de 05/01/2027 sem prova de plano adaptado.
- Sem data ⇒ `BLOQUEADO`; com datas, saída máxima = `MINUTA PARA REVISÃO HUMANA` da **matriz**, nunca de uma conclusão.

## 5. Controles
