# O que o plugin FAZ (e o que NÃO faz)

Transparência total sobre escopo, limites e responsabilidades. **Leia antes de usar o plugin em casos reais.** O Seguros e Sinistros OS **não é parecer jurídico, não substitui o advogado** e **não foi testado no Cowork nativo**: nesta versão, a verificação foi local, por linha de comando e casos fictícios.

## Filosofia

1. **Fonte antes de afirmação.** Todo artigo, prazo, percentual, súmula ou tema vem de uma cópia local de fonte oficial, com arquivo e linha. Notícia, página informativa e consulta pública da Susep são fontes secundárias, não norma.
2. **Cronologia única.** Aviso, cobertura reconhecida e pagamento são marcos diferentes e nunca se misturam.
3. **Revisão final única.** Crivo item a item seguido de R1–R4 sobre a entrega inteira; instruções probabilísticas, sem garantia de execução ou ausência de erro. Cowork nativo ainda não comprovado.

## ✅ O que o plugin faz

- Prepara o caso do **segurado ou do beneficiário**: polo, ramo, datas, documentos e fronteiras.
- Monta o **mapa de cobertura** da apólice anexada, com cláusula e página de cada item.
- Monta a **matriz temporal condicional** (Lei 15.040/2024 × regime anterior × Res. CNSP 496/2026 para danos), sem escolher o regime.
- Entrega **prazos por marco, ramo e regime** em tabela com fonte, nunca um "prazo único".
- Redige minutas de aviso de sinistro, respostas a pedidos de documentos, pedido de reconsideração e proposta de acordo.
- Analisa a recusa em matriz **fundamento × prova × resposta**, com alternativas e riscos.
- Prepara **briefing** de cobrança judicial, tutela de urgência e quesitos de perícia, para revisão do advogado.
- Concilia **valor reconhecido × valor pago** e prepara a prestação de contas ao cliente.
- Confere as **contas em reais** (conciliação, comparação do acordo e reembolso de salvamento) com um script determinístico, só Python padrão e sem rede, que devolve a memória de cálculo com a regra e a fonte de cada número; onde não há Python, entrega a conta aberta para você conferir à mão.

## ❌ O que o plugin NÃO faz

- **Não atua para a seguradora**, corretor ou regulador (sem modo dual).
- **Não trata** plano de saúde, seguro-fiança locatícia, proteção patrimonial mutualista, benefício de seguro no inventário, DPVAT/SPVAT, nem os ramos rural, garantia, crédito, transporte de carga e bilhete: devolve `FORA DO RECORTE` com a rota.
- **Não afirma qual regime rege o caso**: o corpus não tem regra de transição localizada nem jurisprudência sobre a aplicação no tempo da Lei 15.040.
- **Não confirma cobertura nem pagamento** e não promete resultado.
- **Não apresenta jurisprudência como "entendimento atual"**: as compilações do STJ capturadas são de 2025, anteriores à vigência declarada da lei.
- **Não calcula correção monetária nem juros**: índices e taxas não estão no corpus.
- **Não envia nada** a seguradora, órgão ou serviço externo; não protocola; não dá ato por praticado sem comprovante.
- **Não emite laudo**, não estima dano técnico e não substitui perito.

## 🔒 Funções bloqueadas por falta de fonte nesta versão

| Função | Por quê |
|---|---|
| Dizer qual regime se aplica ao caso | sem regra de transição e sem jurisprudência temporal capturadas |
| Tratar 11/12/2025 como data "da lei" | a data é declarada pela Susep; a lei diz só "1 ano da publicação" |
| Checklist documental fechado por ramo | a lista vem das condições de cada apólice |
| Tese jurisprudencial atual | compilações anteriores à vigência; sem decisões posteriores |
| Correção, juros e saldo atualizado | índices fora do corpus |
| Prazos de ouvidoria como norma | Circular Susep 643/2021 não capturada |
| Conteúdo das consultas públicas da Susep | minutas não capturadas |
| Norma final de seguro de pessoas | não publicada no corpus; só consulta pública |
| Legitimidade conclusiva em seguro de vida coletivo | leitura conjunta da lei e do Tema 1.112 não feita |
| Exibição de documento e produção antecipada de prova | delegadas ao plugin Cível |

Nenhuma das 18 skills ficou inteiramente bloqueada; as funções acima saem como `PENDENTE DE FONTE` ou `BLOQUEADO`.

## 🤝 Responsabilidades

| Quem | O quê |
|---|---|
| **O plugin** | organiza fatos e documentos, cita a fonte local, aponta tensões e pendências, redige minutas para revisão |
| **Você (advogado)** | fornece documentos e datas, confere as fontes, decide o regime e a estratégia, revisa e assina |
| **Seguradora** | regula, liquida e decide a cobertura |
| **Perito** | produz a prova técnica |

## 📜 Notas legais

Uso sujeito à licença do plugin e ao sigilo profissional. Dados do caso ficam na pasta privada do advogado.
