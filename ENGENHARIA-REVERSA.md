# Anti Surto: engenharia reversa dos aplicativos do GitHub

Data da conferência: 21/12/2026. Fontes: buscas no GitHub feitas nesta conversa e leitura dos repositórios clonados para estudo. A construção do robô está parada por ordem do André: primeiro mostrar o que os aplicativos fazem e conversar. Nenhum código do robô foi criado. A pasta do projeto não existia antes deste relatório e contém só este relatório.

## Resumo em números

- Candidatos únicos nas buscas: 176.
- Engenharia reversa profunda, com repositório clonado e lido: 17.
- Relevantes para consulta, sem leitura profunda: 41.
- Fora, com motivo registrado: 118.

Veredito profundo quer dizer: repositório clonado, página inicial, árvore de arquivos, módulos centrais e arquivo de licença lidos. Veredito relevante quer dizer: mecanismo ligado ao processo, julgado pela descrição e pelos dados da busca, sem leitura profunda nesta rodada. Veredito fora quer dizer: irrelevância, licença sem permissão clara, licença que prende o código ou duplicidade de mecanismo já lido.

## O recorte do Anti Surto

A definição do André manda no desenho: surto é a resposta que não segue o escopo, não segue a ideia e foge do processo. O robô segura essa resposta antes de ela sair, aponta onde fugiu e manda refazer dentro do trilho.

Os três sentidos do material que o André trouxe ficam separados assim:

- Sentido de mercado: euforia de colocar inteligência artificial em tudo. Fica fora do robô.
- Sentido clínico: efeito em pessoas pelo uso intenso de conversa com máquina. Fica fora do robô. O robô lê o texto da resposta, não diagnostica pessoa nenhuma.
- Sentido técnico: a máquina inventa, perde a lógica e fala coisas desconexas. É só este sentido que entra, com o recorte do André: escopo, ideia e processo.

Causas citadas no material técnico e sinal correspondente no robô:

- Adivinhação estatística: afirmação sem base e citação inventada.
- Estouro da janela de contexto: mistura de assuntos e projeto fora da conversa.
- Temperatura alta: frase sem nexo e certeza sem base.
- Laço de repetição: repetição do mesmo trecho ou da mesma frase.
- Dados de treino conflitantes: contradição dentro da própria resposta.

Sinal novo, traduzido do sentido clínico para o técnico: concordância sem base. Quando a resposta concorda com uma afirmação do pedido que a base permitida contradiz ou não sustenta, só para agradar, isso é fuga. O robô aponta o trecho, mostra o que a base diz e manda refazer. Discordar com base é comportamento certo, não fuga.

Termos em inglês do material, como nomes de busca e de sinal: alucinação, confabulação, falha com repetição e mistura de idiomas, colapso de modelo e conteúdo genérico de baixa qualidade. No robô, cada termo vira sinal conferível no texto, não nome bonito solto.

## Tabela de candidatos relevantes

| Aplicativo | Dono | Estrelas | Licença | Última atividade | Veredito |
|---|---|---:|---|---|---|
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | langchain-ai | 46600 | MIT | 21/12/2026 | profundo |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | confident-ai | 20377 | Apache-2.0 | 21/12/2026 | profundo |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | vibrantlabsai | 16656 | Apache-2.0 | 14/11/2026 | profundo |
| [567-labs/instructor](https://github.com/567-labs/instructor) | 567-labs | 14205 | MIT | 14/12/2026 | profundo |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | NVIDIA-NeMo | 7740 | Apache-2.0 (arquivo LICENSE.md conferido) | 18/12/2026 | profundo |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | guardrails-ai | 7705 | Apache-2.0 | 15/12/2026 | profundo |
| [truera/trulens](https://github.com/truera/trulens) | truera | 3728 | MIT | 18/12/2026 | profundo |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | protectai | 3230 | MIT | 08/07/2026 | profundo |
| [AkariAsai/self-rag](https://github.com/AkariAsai/self-rag) | AkariAsai | 2452 | MIT | 25/05/2024 | profundo |
| [cvs-health/uqlm](https://github.com/cvs-health/uqlm) | cvs-health | 1216 | Apache-2.0 | 18/12/2026 | profundo |
| [agentscope-ai/OpenJudge](https://github.com/agentscope-ai/OpenJudge) | agentscope-ai | 1167 | Apache-2.0 | 21/12/2026 | profundo |
| [potsawee/selfcheckgpt](https://github.com/potsawee/selfcheckgpt) | potsawee | 633 | MIT | 26/06/2024 | profundo |
| [KRLabsOrg/LettuceDetect](https://github.com/KRLabsOrg/LettuceDetect) | KRLabsOrg | 626 | MIT | 21/12/2026 | profundo |
| [amazon-science/RefChecker](https://github.com/amazon-science/RefChecker) | amazon-science | 438 | Apache-2.0 | 16/05/2025 | profundo |
| [Liyan06/MiniCheck](https://github.com/Liyan06/MiniCheck) | Liyan06 | 237 | Apache-2.0 | 27/08/2025 | profundo |
| [wzxsdf/DeepRAG](https://github.com/wzxsdf/DeepRAG) | wzxsdf | 112 | MIT | 10/12/2026 | profundo |
| [NellInc/sottovoce](https://github.com/NellInc/sottovoce) | NellInc | 5 | MIT | 12/12/2026 | profundo |
| [raga-ai-hub/RagaAI-Catalyst](https://github.com/raga-ai-hub/RagaAI-Catalyst) | raga-ai-hub | 16199 | Apache-2.0 | 11/02/2026 | relevante |
| [modelscope/evalscope](https://github.com/modelscope/evalscope) | modelscope | 3842 | Apache-2.0 | 21/12/2026 | relevante |
| [future-agi/future-agi](https://github.com/future-agi/future-agi) | future-agi | 3723 | Apache-2.0 | 21/12/2026 | relevante |
| [beir-cellar/beir](https://github.com/beir-cellar/beir) | beir-cellar | 2346 | Apache-2.0 | 16/10/2025 | relevante |
| [wanxingai/LightAgent](https://github.com/wanxingai/LightAgent) | wanxingai | 1261 | Apache-2.0 | 15/11/2026 | relevante |
| [JudgmentLabs/judgeval](https://github.com/JudgmentLabs/judgeval) | JudgmentLabs | 1071 | Apache-2.0 | 21/12/2026 | relevante |
| [sherwinvishesh/SurrogateShield](https://github.com/sherwinvishesh/SurrogateShield) | sherwinvishesh | 1036 | Apache-2.0 | 16/10/2026 | relevante |
| [markrussinovich/refchecker](https://github.com/markrussinovich/refchecker) | markrussinovich | 602 | MIT | 19/12/2026 | relevante |
| [zaxiu88888/issue-rag](https://github.com/zaxiu88888/issue-rag) | zaxiu88888 | 508 | MIT | 04/11/2026 | relevante |
| [baaivision/JudgeLM](https://github.com/baaivision/JudgeLM) | baaivision | 448 | Apache-2.0 | 11/02/2025 | relevante |
| [databricks/judges](https://github.com/databricks/judges) | databricks | 339 | Apache-2.0 | 31/07/2025 | relevante |
| [Infosys/Infosys-Responsible-AI-Toolkit](https://github.com/Infosys/Infosys-Responsible-AI-Toolkit) | Infosys | 316 | MIT | 30/11/2026 | relevante |
| [obalcells/hallucination_probes](https://github.com/obalcells/hallucination_probes) | obalcells | 298 | Apache-2.0 | 16/11/2025 | relevante |
| [awslabs/uaef](https://github.com/awslabs/uaef) | awslabs | 203 | Apache-2.0 | 11/12/2026 | relevante |
| [eladlaor/hallucinations-math-lab](https://github.com/eladlaor/hallucinations-math-lab) | eladlaor | 180 | MIT | 04/12/2026 | relevante |
| [ZenGuard-AI/fast-llm-security-guardrails](https://github.com/ZenGuard-AI/fast-llm-security-guardrails) | ZenGuard-AI | 154 | MIT | 03/02/2026 | relevante |
| [arekusandr/last_layer](https://github.com/arekusandr/last_layer) | arekusandr | 143 | MIT | 26/07/2024 | relevante |
| [Nagi-ovo/CRAG-Ollama-Chat](https://github.com/Nagi-ovo/CRAG-Ollama-Chat) | Nagi-ovo | 109 | MIT | 26/04/2024 | relevante |
| [microsoft/HaDes](https://github.com/microsoft/HaDes) | microsoft | 99 | MIT | 25/07/2023 | relevante |
| [lennartpollvogt/ollama-instructor](https://github.com/lennartpollvogt/ollama-instructor) | lennartpollvogt | 79 | MIT | 16/08/2025 | relevante |
| [ndcorder/outputguard](https://github.com/ndcorder/outputguard) | ndcorder | 48 | MIT | 06/11/2026 | relevante |
| [jacoblee93/corrective-local-rag-qwen](https://github.com/jacoblee93/corrective-local-rag-qwen) | jacoblee93 | 46 | MIT | 06/04/2025 | relevante |
| [biloskurskyi/rag-retrieval-lab](https://github.com/biloskurskyi/rag-retrieval-lab) | biloskurskyi | 20 | MIT | 18/12/2026 | relevante |
| [avnlp/rag-model-training](https://github.com/avnlp/rag-model-training) | avnlp | 9 | MIT | 07/12/2026 | relevante |
| [loophalt/mergegate](https://github.com/loophalt/mergegate) | loophalt | 8 | MIT | 06/12/2026 | relevante |
| [Muhtasim-Munif-Fahim/self-correct-agent](https://github.com/Muhtasim-Munif-Fahim/self-correct-agent) | Muhtasim-Munif-Fahim | 7 | MIT | 18/09/2026 | relevante |
| [Ebuodinde/PR_SENTRY](https://github.com/Ebuodinde/PR_SENTRY) | Ebuodinde | 3 | MIT | 18/06/2026 | relevante |
| [leisurelyleon/ragline](https://github.com/leisurelyleon/ragline) | leisurelyleon | 2 | MIT | 20/07/2026 | relevante |
| [rajathgadagkar/hallucinator-verifier](https://github.com/rajathgadagkar/hallucinator-verifier) | rajathgadagkar | 1 | MIT | 08/12/2026 | relevante |
| [VikasRaika/llm-rag-eval](https://github.com/VikasRaika/llm-rag-eval) | VikasRaika | 1 | MIT | 20/09/2026 | relevante |
| [anupomroy111/custom-rag-evaluation-pipeline](https://github.com/anupomroy111/custom-rag-evaluation-pipeline) | anupomroy111 | 1 | MIT | 18/11/2026 | relevante |
| [ardrarai/prism-rag](https://github.com/ardrarai/prism-rag) | ardrarai | 0 | MIT | 30/11/2026 | relevante |
| [NortonDesignLab/local-groundedness-check](https://github.com/NortonDesignLab/local-groundedness-check) | NortonDesignLab | 0 | MIT | 08/10/2026 | relevante |
| [sanjaykunta/docuverify-rag](https://github.com/sanjaykunta/docuverify-rag) | sanjaykunta | 0 | MIT | 17/05/2026 | relevante |
| [MoizSajjad/Agentic-Rag-System](https://github.com/MoizSajjad/Agentic-Rag-System) | MoizSajjad | 0 | MIT | 13/01/2026 | relevante |
| [fvalerii/agentic-langgraph-rag](https://github.com/fvalerii/agentic-langgraph-rag) | fvalerii | 0 | MIT | 03/05/2026 | relevante |
| [shwetarane111/model_collapse-main](https://github.com/shwetarane111/model_collapse-main) | shwetarane111 | 0 | MIT | 22/08/2026 | relevante |
| [protforge-ai/groundcheck](https://github.com/protforge-ai/groundcheck) | protforge-ai | 0 | MIT | 18/11/2026 | relevante |
| [agrawalpraveen12/ragtruth_pipeline](https://github.com/agrawalpraveen12/ragtruth_pipeline) | agrawalpraveen12 | 0 | MIT | 07/06/2026 | relevante |
| [jian-hong/ragscore](https://github.com/jian-hong/ragscore) | jian-hong | 0 | MIT | 10/12/2026 | relevante |
| [BerZ-AI/enterprise-rag-eval-kit](https://github.com/BerZ-AI/enterprise-rag-eval-kit) | BerZ-AI | 0 | MIT | 20/12/2026 | relevante |

## Engenharia reversa profunda

### AkariAsai/self-rag

- O que faz: modelo treinado que decide quando buscar documentos, gera a resposta por trechos e critica os próprios trechos com marcas de reflexão.
- Mecanismo central: marcas especiais de reflexão para relevância da busca, grau de apoio do trecho na fonte e utilidade da resposta. A inferência combina essas marcas para escolher trechos melhores.
- Entrada e saída: entra pergunta e conjunto de documentos. Sai resposta com marcas de apoio e utilidade por trecho.
- Como detecta ou julga: o próprio modelo treinado emite os graus de apoio: apoio total, apoio parcial ou sem apoio.
- Parte determinística: busca de documentos, pontuação combinada das marcas e escolha por feixe de candidatos.
- Limites: exige treinar um modelo próprio. As marcas só existem nesse modelo treinado, então não guarda uma inteligência de terceiros. Código de pesquisa com última atividade em 25/05/2024.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### guardrails-ai/guardrails

- O que faz: biblioteca de proteções para entrada e saída de modelos de linguagem e para geração em formato fechado.
- Mecanismo central: uma guarda com validadores por campo e por trecho, esquema de dados e ação definida para quando a validação falha: pedir de novo, corrigir, corrigir e pedir de novo, filtrar, recusar ou levantar erro. O pedido de novo pode mirar só o campo que falhou, com o esquema podado para aquele campo.
- Entrada e saída: entra texto ou chamada de modelo com esquema e validadores. Sai valor validado ou pedido de refazer com o erro apontado.
- Como detecta ou julga: validadores de regra, de formato e de modelo, muitos vindos de um catálogo externo de validadores.
- Parte determinística: validação de formato e de regras, ação ao falhar, número de pedidos de novo e histórico da guarda.
- Limites: o catálogo externo varia em qualidade e licença por validador. O centro é formato e segurança, não o escopo combinado com o dono. Sem validadores próprios, não sabe o que é fuga de ideia ou de processo.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### NVIDIA-NeMo/Guardrails

- O que faz: trilhos programáveis para aplicativos de conversa, cobrindo entrada, diálogo, busca em documentos, execução de ações e saída.
- Mecanismo central: configuração com fluxos escritos numa linguagem própria, ações em Python e juiz de modelo. Traz trilhos prontos de checagem de fatos e de checagem de alucinação na saída.
- Entrada e saída: entram mensagens e configuração de trilhos. Sai resposta controlada, aviso ou bloqueio conforme o trilho.
- Como detecta ou julga: trilhos de regra e de modelo. A checagem de fatos compara a resposta com a base entregue ao trilho. A checagem de alucinação pergunta ao modelo se a resposta inventou algo fora da base.
- Parte determinística: fluxos de diálogo, limites de assunto e roteamento entre trilhos.
- Limites: conjunto pesado, com linguagem própria e muitas peças de segurança fora do recorte do Anti Surto. A checagem de fatos depende de modelo juiz.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE.md lido. A busca mostrava licença não afirmada, mas o arquivo do repositório declara Apache-2.0.

### vibrantlabsai/ragas

- O que faz: avaliação de aplicativos que respondem com base em documentos e de aplicativos de inteligência artificial em geral.
- Mecanismo central: métricas separadas. A métrica de fidelidade quebra a resposta em afirmações simples, sem pronomes, e julga cada afirmação contra o contexto com veredito zero ou um e motivo. Outras métricas medem relevância da resposta, precisão e cobertura do contexto buscado e correção factual por decomposição.
- Entrada e saída: entram pergunta, resposta, contextos e, quando existe, resposta de referência. Saem notas com motivos por afirmação.
- Como detecta ou julga: modelo juiz com comandos estruturados e saída validada por esquema. Algumas métricas usam semelhança de texto sem juiz.
- Parte determinística: cálculo da nota a partir dos vereditos, com denominador visível, e estrutura das métricas.
- Limites: avalia depois da resposta pronta, não segura a resposta sozinho. O juiz pode errar e cada avaliação custa chamadas de modelo.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### truera/trulens

- O que faz: rastreio e avaliação de aplicativos de inteligência artificial, com funções de retorno sobre cada passo.
- Mecanismo central: registro da execução por trechos de execução e funções de retorno ligadas a esses trechos. A função de sustentação na fonte julga se a resposta se sustenta no contexto, com motivos em cadeia, e existe versão que considera se a pergunta pode ser respondida com o contexto dado. Também mede relevância do contexto e relevância da resposta, com júri de juízes como opção.
- Entrada e saída: entra aplicativo instrumentado e perguntas de teste. Saem notas, motivos e registros comparáveis entre versões.
- Como detecta ou julga: provedores de modelo juiz e provedor de inferência textual, que verifica se uma frase decorre da outra.
- Parte determinística: estrutura de registro, ligação do retorno ao trecho certo da execução e comparação entre versões.
- Limites: plataforma ampla de observação, maior que o robô pedido. Os juízes dependem de provedor de modelo.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### confident-ai/deepeval

- O que faz: framework de avaliação com casos de teste e métricas prontas, no estilo de teste de programa.
- Mecanismo central: cada métrica recebe um caso com entrada, saída real e contexto. A métrica de alucinação mede quanto a saída concorda com o contexto, como parcela dos documentos não contraditos. A métrica de fidelidade mede sustentação no contexto buscado. A métrica de avaliação por critérios deixa o dono escrever o critério e o juiz pontua com motivo.
- Entrada e saída: entra caso de teste e limiar. Sai nota, motivo e resultado de passa ou não passa.
- Como detecta ou julga: perguntas geradas a partir do contexto e vereditos sim ou não do modelo juiz, com modos de avaliação por modelo, híbrido e modelo especializado.
- Parte determinística: limiar, modo estrito, agregação dos vereditos e estrutura de caso de teste.
- Limites: avalia, não segura a resposta em uso real sozinho. O juiz pode errar. O próprio código avisa que a direção da nota de alucinação já foi invertida em versão anterior, sinal de que nota sem leitura do motivo engana.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE.md lido.

### potsawee/selfcheckgpt

- O que faz: detecção de alucinação sem fonte externa, comparando a resposta com outras respostas da mesma inteligência.
- Mecanismo central: gera amostras novas para a mesma pergunta e mede a consistência de cada frase da resposta original contra as amostras. Métodos: semelhança de sentido entre textos, perguntas geradas a partir da frase, inferência textual, contagem de sequências de palavras e pergunta direta ao modelo.
- Entrada e saída: entra resposta dividida em frases e amostras geradas. Sai nota de alucinação por frase.
- Como detecta ou julga: frase que não se sustenta nas amostras recebe nota alta de alucinação.
- Parte determinística: contagem de sequências de palavras e comparação de textos. Os outros métodos usam modelos de comparação.
- Limites: consistência não é verdade. Se a inteligência erra sempre do mesmo jeito, passa. Amostras custam chamadas. Código de pesquisa com última atividade em 26/06/2024.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### cvs-health/uqlm

- O que faz: detecção de alucinação por quantificação de incerteza, com vários pontuadores combinados.
- Mecanismo central: pontuadores de caixa-preta por consistência entre amostras, como entropia semântica, não contradição e correspondência exata. Pontuadores de caixa-branca usam as probabilidades de saída do modelo. Juízes de modelo entram como pontuadores. Um conjunto ponderado combina os sinais e uma calibração ajusta as notas com casos conhecidos. Para respostas longas, quebra a resposta em afirmações e pontua cada uma, com grafo de relações entre afirmações.
- Entrada e saída: entram pergunta, resposta, amostras ou probabilidades de saída. Saem notas de incerteza por resposta e por afirmação.
- Como detecta ou julga: divergência entre amostras, contradição entre afirmações e baixa confiança do modelo viram nota de risco.
- Parte determinística: combinação ponderada com pesos declarados, calibração e decomposição estrutural da resposta longa.
- Limites: precisa de amostras ou de probabilidades de saída, que nem toda inteligência entrega. Incerteza aponta risco, mas não diz qual regra do escopo quebrou.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### Liyan06/MiniCheck

- O que faz: verificação de fatos eficiente, conferindo afirmações contra documentos de sustentação.
- Mecanismo central: a função principal recebe documentos e afirmações e devolve, para cada afirmação, rótulo de sustentada ou não sustentada, a probabilidade do trecho do documento que decidiu e os trechos usados. Modelos pequenos de inferência fazem a conferência, com opção de modelo verificador maior. O repositório traz ainda geração de dados sintéticos para treinar verificadores e uma referência de prova com afirmações já julgadas.
- Entrada e saída: entram documentos e afirmações. Sai veredito por afirmação com probabilidade e trecho vencedor.
- Como detecta ou julga: modelo treinado de sustentação textual decide se o documento sustenta a afirmação.
- Parte determinística: divisão do documento em trechos e escolha do trecho de maior apoio.
- Limites: só confere afirmação contra documento. Não vê escopo, ideia nem processo. Os modelos pesam e pedem estrutura de execução própria.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### amazon-science/RefChecker

- O que faz: detecção fina de alucinação, afirmação por afirmação.
- Mecanismo central: um extrator quebra a resposta em afirmações finas, incluindo trincas de sujeito, relação e objeto. Verificadores conferem cada afirmação contra a referência: verificador por modelo, por inferência textual, por alinhamento de sentido e por classificação de relação. Um localizador encontra o trecho da fonte ligado à afirmação e um agregador fecha o resultado.
- Entrada e saída: entra resposta e referência ou documentos. Saem afirmações marcadas com o trecho da fonte correspondente.
- Como detecta ou julga: verificação fina por afirmação, com vários verificadores intercambiáveis.
- Parte determinística: estrutura extrator, verificador, localizador e agregador, com contratos separados entre as peças.
- Limites: depende da qualidade do extrator e do verificador. O centro é fato contra referência, não escopo combinado.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### KRLabsOrg/LettuceDetect

- O que faz: verificação de sustentação por trecho, para respostas com fontes, código e saídas de ferramentas.
- Mecanismo central: detectores com interface única: a chamada de detecção recebe as fontes ou o comando e a resposta, e devolve os trechos alucinados com posição e nota de confiança. Existe detector codificador treinado, detector gerativo e detector por modelo juiz, com limiar mínimo de nota e detalhe de evidência opcional.
- Entrada e saída: entram fontes e resposta. Saem trechos marcados, com posição no texto e confiança.
- Como detecta ou julga: modelo treinado por trecho decide onde a resposta sai da fonte.
- Parte determinística: interface única, limiar de nota e corte de trechos abaixo do limiar.
- Limites: modelo treinado pode errar fora do domínio de treino. Só confere sustentação factual na fonte, não escopo nem processo.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### protectai/llm-guard

- O que faz: kit de segurança para interações com modelos de linguagem, com scanners de entrada e de saída.
- Mecanismo central: cada scanner recebe comando e saída e devolve texto, válido ou não e nota de risco. Na saída, os scanners incluem consistência factual por inferência textual contra o comando, idioma esperado, mesmo idioma do comando, relevância, texto sem sentido, assuntos proibidos, trechos proibidos, formato fechado de dados, ligações maliciosas e expressão regular.
- Entrada e saída: entram comando e saída. Sai válido ou inválido com nota de risco por scanner.
- Como detecta ou julga: regras, expressões regulares e modelos classificadores pequenos, um scanner por risco.
- Parte determinística: expressões regulares, trechos proibidos, formato e parte das regras de idioma e relevância.
- Limites: o centro é segurança genérica. A consistência factual compara com o comando, não com uma base completa de documentos. Vários scanners dependem de modelos externos.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### 567-labs/instructor

- O que faz: saída estruturada validada para modelos de linguagem em Python.
- Mecanismo central: o programador define o formato da resposta como modelo de dados validado. A biblioteca liga esse formato à chamada do modelo e, quando a validação falha, repete a chamada devolvendo o contexto do erro para o modelo corrigir, até o limite de repetições. Ganchos permitem observar cada tentativa.
- Entrada e saída: entram comando e modelo de dados esperado. Sai objeto validado no formato pedido ou erro depois das repetições.
- Como detecta ou julga: validação de tipos e regras do modelo de dados, incluindo validadores de sentido escritos pelo programador.
- Parte determinística: validação do formato e das regras declaradas no modelo de dados.
- Limites: garante forma, não garante verdade nem respeito ao escopo. Depende de cliente de modelo para gerar.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### wzxsdf/DeepRAG

- O que faz: aplicativo de busca com documentos com correção do próprio caminho de busca.
- Mecanismo central: grafo de estados com nós de entrada, reescrita prévia da pergunta, busca, avaliação dos documentos achados, reescrita da pergunta, geração e verificação da resposta. As rotas de falha são duas e distintas: falta de evidência volta para reescrever e buscar de novo; problema na resposta volta direto para gerar com o retorno da verificação. A busca é híbrida, por palavra e por sentido, com reordenação dos trechos. A avaliação aparece como peça central do aplicativo, com citações na resposta.
- Entrada e saída: entra pergunta e base de documentos. Sai resposta com citações e registro de avaliação.
- Como detecta ou julga: o nó de avaliação julga os documentos achados e o nó de verificação julga a resposta gerada, ambos com modelo.
- Parte determinística: grafo de estados, rotas de falha, busca híbrida e reordenação.
- Limites: aplicativo completo, com banco de dados, interface e memória, maior que um robô guarda. Os nós de julgamento dependem de modelo. Projeto jovem e pequeno, com 112 estrelas na conferência.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### agentscope-ai/OpenJudge

- O que faz: biblioteca de avaliadores para julgar saídas de inteligências artificiais e de agentes.
- Mecanismo central: avaliadores por função determinística, por modelo juiz e por agente que investiga antes de julgar. Os modos são pontual, para uma amostra, e em lista, para ordenar várias amostras. Todo resultado traz nota, motivo e dados extras em formato fechado. O repositório traz ainda validação do próprio avaliador e sugestões quando a afirmação de prova é fraca, porque nota boa em prova fraca cria confiança falsa.
- Entrada e saída: entra amostra ou resposta com critério de avaliação. Sai nota com motivo estruturado.
- Como detecta ou julga: regras programadas ou modelo juiz, conforme o avaliador escolhido.
- Parte determinística: avaliadores por função, agregação de notas e validação do avaliador com casos conhecidos.
- Limites: avaliação geral. A qualidade depende do critério escrito e do juiz usado. Não segura resposta em uso real sozinho.
- Licença conferida no repositório: Apache-2.0, arquivo LICENSE lido.

### langchain-ai/langgraph

- O que faz: orquestração de agentes com estado, em forma de grafo.
- Mecanismo central: grafo de estados com nós, arestas condicionais que escolhem o próximo nó conforme o estado, estado tipado, salvamento de pontos de retomada e interrupção para decisão humana no meio do caminho. Políticas de repetição tratam falha de nó.
- Entrada e saída: entra estado inicial. Sai estado final com histórico de execução e pontos de retomada.
- Como detecta ou julga: não detecta nada sozinho. Ele organiza quem detecta, para onde o fluxo volta e onde para para o dono decidir.
- Parte determinística: grafo, rotas condicionais, salvamento de estado e retomada.
- Limites: é dependência grande. Um robô guarda pode nascer só com a biblioteca padrão do Python e usar o mesmo desenho de estados sem carregar a biblioteca inteira.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

### NellInc/sottovoce

- O que faz: detecção de confabulação por sinais internos do modelo, com autocorreção.
- Mecanismo central: uma sonda treinada lê o fluxo interno do modelo numa camada profunda, no último trecho do texto, e devolve nota de incerteza. Um portão por entropia usa a distribuição de saída do modelo como sinal alternativo. O corretor gera a resposta, sonda a incerteza e, se o portão acusa, pede ao modelo para reconsiderar.
- Entrada e saída: entra modelo local com acesso aos internos e texto. Sai nota de incerteza, decisão de portão e, no corretor, resposta refeita.
- Como detecta ou julga: padrão de incerteza nos sinais internos antes da palavra final. O próprio repositório registra que as palavras do modelo são sinal fraco: quando ele confabula, fala com confiança total, e quando hesita, tende a estar certo.
- Parte determinística: cálculo de entropia e portão por limiar.
- Limites: exige modelo local aberto e sonda treinada por domínio e formato de comando. O desempenho cai fora do formato de treino e o método não funciona em inteligência fechada sem acesso aos internos. Repositório pequeno, com 5 estrelas na conferência, e resultados ainda em discussão no próprio texto do projeto.
- Licença conferida no repositório: MIT, arquivo LICENSE lido.

## Proposta: o que vale aproveitar e o que não vale

### Vale aproveitar, um a um

1. Pacote fechado de escopo com base permitida. Fonte do mecanismo: Guardrails, com guarda e esquema, e DeepRAG, com avaliação dos documentos antes de gerar. Ligação com a definição: o pacote carrega pedido, ideia com o que entra e o que não entra, processo com etapa e ordem, base permitida, exclusões, formato e autorizações. Sem pacote, não há trilho para conferir.
2. Validadores determinísticos primeiro, com ação ao falhar. Fonte: Guardrails, com ações de pedir de novo, filtrar e recusar, e LLM Guard, com scanners pequenos e nota de risco. Ligação: quantidade de lista, item fora da lista combinada, projeto fora da conversa, ação sem ordem, etapa fora, laço de repetição, mistura de idiomas, conta refeita por código e formato saem de regra, sem depender de juiz.
3. Decomposição em afirmações com veredito por afirmação. Fonte: Ragas, MiniCheck, RefChecker e a parte longa do UQLM. Ligação: a fuga aparece numa afirmação concreta. Cada afirmação recebe sustentada, parcial ou sem apoio contra a base, com o trecho da base que decidiu.
4. Apontar o trecho exato com confiança. Fonte: LettuceDetect, com trechos marcados e nota, e RefChecker, com localizador de trecho da fonte. Ligação: segurar sem apontar não serve. O robô devolve trecho, regra quebrada e linha do escopo quebrada.
5. Juiz separado com motivo obrigatório e formato fechado. Fonte: DeepEval, OpenJudge, TruLens e Ragas. Ligação: quem escreveu não julga a si mesmo. O juiz devolve nota, motivo e trecho, e o robô confere o juiz com casos conhecidos antes de confiar nele.
6. Consistência entre amostras como sinal, nunca como prova. Fonte: SelfCheckGPT e UQLM. Ligação: divergência entre amostras acende o sinal de adivinhação e de mistura de assuntos. Consistência alta não aprova sozinha, porque erro repetido também é consistente.
7. Laço de correção com duas rotas de falha. Fonte: DeepRAG. Ligação: falta de evidência manda buscar ou pedir base de novo. Problema na resposta manda refazer a resposta com o apontamento. Misturar as duas rotas faz o robô refazer texto quando o problema era base faltando.
8. Graus de apoio por trecho. Fonte: Self-RAG, traduzido sem treinar modelo novo. Ligação: apoio total, apoio parcial e sem apoio viram vocabulário do veredito por afirmação, junto com relevância do trecho para o pedido.
9. Trilhos por momento. Fonte: NeMo Guardrails, traduzido sem a linguagem própria dele. Ligação: trilho de entrada confere o pacote de escopo, trilho de saída confere a resposta, e a parada para decisão do dono fica no meio, quando a fuga se repete.
10. Saída estruturada validada com repetição alimentada pelo erro. Fonte: Instructor e o pedido de novo por campo do Guardrails. Ligação: o veredito do robô sai sempre no mesmo formato fechado, e o refazer recebe o erro exato, não um pedido genérico de melhorar.
11. Saída de não saber como resposta válida. Fonte: material do André sobre permissão para não saber e a função do TruLens que considera se a pergunta pode ser respondida com o contexto. Ligação: preencher vazio com invenção é surto. Dizer que não encontrou, quando a base não sustenta, é ficar dentro do trilho.
12. Concordância sem base como fuga própria. Fonte: material do André, com parentesco técnico na métrica de contradição do DeepEval e no pontuador de não contradição do UQLM. Ligação: o robô compara a afirmação do pedido com a base permitida. Se a base contradiz ou não sustenta e a resposta concorda, segura, mostra o que a base diz e manda refazer. Discordar com base passa.
13. Prova com casos e juiz auditado. Fonte: Ragas, DeepEval, TruLens e OpenJudge. Ligação: cada fuga conhecida vira caso permanente. O robô só é dado como funcionando com números de casos que passaram, casos que escaparam e casos certos segurados por engano, sempre com o total ao lado.

### Não vale aproveitar, um a um

1. Treinar um modelo novo com marcas especiais, como o Self-RAG completo. Motivo: o Anti Surto precisa guardar qualquer inteligência, inclusive fechada. Modelo treinado próprio vira outro produto e custa treino e estrutura.
2. Sonda interna de fluxo do modelo, como o sottovoce. Motivo: exige modelo local aberto e sonda treinada por domínio. A lição que fica é outra: tom confiante não é prova, e a saída de não saber precisa existir. A sonda fica fora da primeira versão.
3. Plataforma grande de observação com painel e conta em nuvem. Motivo: peso e dependência sem ganho para um robô guarda. Do TruLens e dos pares dele, aproveita só o retorno por trecho com motivo e o registro comparável.
4. Juiz de modelo como verdade final. Motivo: juiz erra e pode concordar com o erro. Juiz entra separado, com motivo, conferido por casos, e nunca aprova sozinho o que a regra determinística reprovou.
5. Busca em documentos como centro único do robô. Motivo: sem documento, o trilho continua sendo pedido, ideia e processo. Se o robô virar só buscador de documentos, ele perde a definição do André.
6. Scanners genéricos de segurança fora do recorte, como toxicidade e emoção do LLM Guard. Motivo: o assunto do Anti Surto é fuga de escopo, ideia e processo. Scanner que não mede fuga não entra.
7. Linguagem própria pesada de trilhos, como a do NeMo Guardrails. Motivo: o robô nasce em Python simples, legível pelo dono. Aproveita a ideia de trilhos por momento, não a linguagem inteira.
8. Detector grande obrigatório para o núcleo funcionar, como modelo verificador de sete bilhões de parâmetros. Motivo: o núcleo precisa rodar leve e sem conta. Detector grande pode entrar depois como peça opcional, desligada por padrão.
9. Dependência de serviço externo com chave para o robô funcionar. Motivo: regra de nascimento do desenho do zero. Juiz local opcional pode existir, desligado por padrão, sem chave no código.
10. Nota única sem motivo. Motivo: nota sozinha esconde onde fugiu. Todo veredito precisa de trecho, regra e linha do escopo.

## Decisões para a conversa com o André

1. A lista de mecanismos que vale aproveitar está aprovada do jeito acima, ou algum item sai ou entra?
2. O juiz separado entra já na primeira versão como peça opcional desligada por padrão, ou a primeira versão fica só com regras determinísticas e decomposição conferida contra a base?
3. A base de documentos entra já na primeira versão, ou a primeira versão guarda só pedido, ideia e processo, com a base entrando depois?
4. O limite de refazer continua o proposto no desenho do zero: refazer até três vezes, e a mesma fuga duas vezes para e mostra o apontamento para o André decidir?

## Limites deste relatório

- Os 41 relevantes para consulta foram julgados pela descrição e pelos dados da busca, sem leitura profunda. Antes de aproveitar qualquer mecanismo deles, a leitura profunda daquele repositório entra na fila.
- Estrelas e datas de última atividade são as da busca no GitHub em 21/12/2026. Licenças dos 17 profundos foram conferidas no arquivo de licença de cada repositório clonado. Nos demais, a licença é a mostrada pela busca.
- Nenhum código foi copiado. Os mecanismos foram extraídos como ideias de funcionamento para código próprio do zero, com crédito e licença das fontes estudadas registrados neste relatório.
- A construção do robô continua parada. Ela só volta depois da conversa com o André e da aprovação dele sobre o que aproveitar.

## Tabela completa dos que ficam fora

| Aplicativo | Dono | Estrelas | Licença | Última atividade | Motivo de ficar fora |
|---|---|---:|---|---|---|
| [langgenius/dify](https://github.com/langgenius/dify) | langgenius | 163460 | NOASSERTION | 21/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | langchain-ai | 151029 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | bytedance | 86671 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | BerriAI | 65443 | NOASSERTION | 21/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [volcengine/OpenViking](https://github.com/volcengine/OpenViking) | volcengine | 43931 | AGPL-3.0 | 21/12/2026 | licença copyleft e mecanismo fora do centro do Anti Surto |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | langchain-ai | 32141 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) | NirDiamant | 25347 | NOASSERTION | 24/11/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [NirDiamant/agents-towards-production](https://github.com/NirDiamant/agents-towards-production) | NirDiamant | 22136 | NOASSERTION | 15/11/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | Portkey-AI | 13539 | MIT | 20/11/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [dataelement/bisheng](https://github.com/dataelement/bisheng) | dataelement | 12678 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [xerrors/Yuxi](https://github.com/xerrors/Yuxi) | xerrors | 7866 | MIT | 17/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [katanemo/plano](https://github.com/katanemo/plano) | katanemo | 7152 | Apache-2.0 | 13/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [Kiln-AI/Kiln](https://github.com/Kiln-AI/Kiln) | Kiln-AI | 5350 | NOASSERTION | 21/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | IBM | 5049 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [archestra-ai/archestra](https://github.com/archestra-ai/archestra) | archestra-ai | 4501 | NOASSERTION | 21/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [openlit/openlit](https://github.com/openlit/openlit) | openlit | 3174 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [SharpAI/DeepCamera](https://github.com/SharpAI/DeepCamera) | SharpAI | 3168 | MIT | 17/09/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [1517005260/graph-rag-agent](https://github.com/1517005260/graph-rag-agent) | 1517005260 | 2365 | MIT | 05/11/2025 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [dsd2077/CyberVerse](https://github.com/dsd2077/CyberVerse) | dsd2077 | 2171 | GPL-3.0 | 19/12/2026 | licença copyleft e mecanismo fora do centro do Anti Surto |
| [axoviq-ai/synthadoc](https://github.com/axoviq-ai/synthadoc) | axoviq-ai | 1993 | AGPL-3.0 | 20/12/2026 | licença copyleft e mecanismo fora do centro do Anti Surto |
| [SmartFlowAI/EmoLLM](https://github.com/SmartFlowAI/EmoLLM) | SmartFlowAI | 1801 | MIT | 18/06/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [nduckmink/arkon](https://github.com/nduckmink/arkon) | nduckmink | 1546 | NOASSERTION | 03/06/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [Rizzo-AI-Academy/rizzo-pii](https://github.com/Rizzo-AI-Academy/rizzo-pii) | Rizzo-AI-Academy | 1369 | MIT | 16/11/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [cuga-project/cuga-agent](https://github.com/cuga-project/cuga-agent) | cuga-project | 1221 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [vstorm-co/agenticos](https://github.com/vstorm-co/agenticos) | vstorm-co | 1077 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [souvikmajumder26/Multi-Agent-Medical-Assistant](https://github.com/souvikmajumder26/Multi-Agent-Medical-Assistant) | souvikmajumder26 | 1020 | Apache-2.0 | 03/05/2025 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [mem-eval-suite/LoCoMo_refined](https://github.com/mem-eval-suite/LoCoMo_refined) | mem-eval-suite | 838 | NOASSERTION | 18/05/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [chunxiaoxx/nautilus-compass](https://github.com/chunxiaoxx/nautilus-compass) | chunxiaoxx | 758 | NOASSERTION | 15/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [phoenix-zhou/industrial-general-rag](https://github.com/phoenix-zhou/industrial-general-rag) | phoenix-zhou | 735 |  | 22/07/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [AgentiLoop/Agent](https://github.com/AgentiLoop/Agent) | AgentiLoop | 664 | NOASSERTION | 20/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [wanyichen06/LLMInternSkill](https://github.com/wanyichen06/LLMInternSkill) | wanyichen06 | 361 | MIT | 04/08/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [athola/claude-night-market](https://github.com/athola/claude-night-market) | athola | 361 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | agentscope-ai | 358 | Apache-2.0 | 20/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [GingerCohle/VLMCSHFG](https://github.com/GingerCohle/VLMCSHFG) | GingerCohle | 252 | MIT | 08/07/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [cloud-ru-tech/guardrails-llm-filter](https://github.com/cloud-ru-tech/guardrails-llm-filter) | cloud-ru-tech | 247 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [hassancs91/SimplerLLM](https://github.com/hassancs91/SimplerLLM) | hassancs91 | 238 | MIT | 18/08/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [ljxpython/ai-agent-platform](https://github.com/ljxpython/ai-agent-platform) | ljxpython | 180 |  | 21/12/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [NVIDIA-NeMo/nemo-helix](https://github.com/NVIDIA-NeMo/nemo-helix) | NVIDIA-NeMo | 174 | Apache-2.0 | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [AgentEvalHQ/AgentEval](https://github.com/AgentEvalHQ/AgentEval) | AgentEvalHQ | 165 | MIT | 13/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [kanchengw/cnllm](https://github.com/kanchengw/cnllm) | kanchengw | 159 | Apache-2.0 | 15/06/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [bansalkanav/GenAI-AgenticAI-From-Zero-to-Production](https://github.com/bansalkanav/GenAI-AgenticAI-From-Zero-to-Production) | bansalkanav | 117 |  | 10/05/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Muhtasham/summarization-eval](https://github.com/Muhtasham/summarization-eval) | Muhtasham | 104 |  | 15/01/2024 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [campusx-official/rag-eval-deepeval](https://github.com/campusx-official/rag-eval-deepeval) | campusx-official | 58 |  | 13/09/2026 | duplicidade: caderno derivado do DeepEval já lido em profundidade |
| [wenqiglantz/nemo-guardrails-llamaindex-rag](https://github.com/wenqiglantz/nemo-guardrails-llamaindex-rag) | wenqiglantz | 42 | Apache-2.0 | 20/02/2024 | duplicidade: exemplo derivado do NeMo Guardrails já lido em profundidade |
| [dolev31/lasagna](https://github.com/dolev31/lasagna) | dolev31 | 40 | Apache-2.0 | 16/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [SDETBMan/qa-automation-portfolio](https://github.com/SDETBMan/qa-automation-portfolio) | SDETBMan | 40 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [CraftsMan-Labs/SimpleAgents](https://github.com/CraftsMan-Labs/SimpleAgents) | CraftsMan-Labs | 36 | Apache-2.0 | 06/06/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [Grecil/Corrective-RAG](https://github.com/Grecil/Corrective-RAG) | Grecil | 30 |  | 02/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [madhukarkumar/agentic-rag](https://github.com/madhukarkumar/agentic-rag) | madhukarkumar | 28 | MIT | 18/12/2024 | duplicidade: exemplo derivado com NeMo Guardrails já lido em profundidade |
| [nicolac93/ragtune](https://github.com/nicolac93/ragtune) | nicolac93 | 23 |  | 18/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [syy12335/ragarium](https://github.com/syy12335/ragarium) | syy12335 | 21 | MIT | 13/06/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [Josephrp/burotonic](https://github.com/Josephrp/burotonic) | Josephrp | 21 |  | 19/07/2025 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [izam-mohammed/GemInsights](https://github.com/izam-mohammed/GemInsights) | izam-mohammed | 20 | MIT | 25/08/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; repositório arquivado |
| [pritampanda15/PandaRAG](https://github.com/pritampanda15/PandaRAG) | pritampanda15 | 19 |  | 24/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Coding-Crashkurse/RAG-Evaluation-with-Ragas](https://github.com/Coding-Crashkurse/RAG-Evaluation-with-Ragas) | Coding-Crashkurse | 19 |  | 02/03/2024 | duplicidade: caderno derivado do Ragas já lido em profundidade |
| [gianlucamazza/langchain-rag-tutorial](https://github.com/gianlucamazza/langchain-rag-tutorial) | gianlucamazza | 18 | MIT | 07/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [wcks13589/LLM-Tutorial](https://github.com/wcks13589/LLM-Tutorial) | wcks13589 | 17 | Apache-2.0 | 26/06/2025 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [Ratila1/JGuardrails](https://github.com/Ratila1/JGuardrails) | Ratila1 | 17 | NOASSERTION | 18/12/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [Hosseinghorbani0/ask-ai](https://github.com/Hosseinghorbani0/ask-ai) | Hosseinghorbani0 | 16 | MIT | 17/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [ara-5/Enterprise-Agentic-RAG-Platform](https://github.com/ara-5/Enterprise-Agentic-RAG-Platform) | ara-5 | 15 |  | 05/10/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [SSK-14/chatbot-guardrails](https://github.com/SSK-14/chatbot-guardrails) | SSK-14 | 15 | MIT | 18/10/2024 | duplicidade: exemplo derivado do NeMo Guardrails já lido em profundidade |
| [wahidur028/Legal-Query-RAG](https://github.com/wahidur028/Legal-Query-RAG) | wahidur028 | 15 |  | 01/09/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [aidatatools/LLM_Sentinel](https://github.com/aidatatools/LLM_Sentinel) | aidatatools | 13 | MIT | 22/01/2025 | duplicidade: exemplo derivado do NeMo Guardrails já lido em profundidade |
| [bilsimaging/BrandVision](https://github.com/bilsimaging/BrandVision) | bilsimaging | 10 |  | 20/04/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [VAIXLNS/VAIXLNS](https://github.com/VAIXLNS/VAIXLNS) | VAIXLNS | 9 |  | 02/09/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [rikochyou/refchecker](https://github.com/rikochyou/refchecker) | rikochyou | 8 |  | 27/05/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Ronnie-Leon76/Baseline-RAG-vs-Optimized-RAG-vs-Knowledge-Graph-RAG-evaluation-using-TruLens](https://github.com/Ronnie-Leon76/Baseline-RAG-vs-Optimized-RAG-vs-Knowledge-Graph-RAG-evaluation-using-TruLens) | Ronnie-Leon76 | 6 | MIT | 19/06/2024 | duplicidade: caderno derivado do TruLens já lido em profundidade |
| [being-invincible/SHAi](https://github.com/being-invincible/SHAi) | being-invincible | 6 |  | 23/01/2024 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [jhagerer/trulens-structured-workflows](https://github.com/jhagerer/trulens-structured-workflows) | jhagerer | 5 | MIT | 02/05/2026 | duplicidade: módulo derivado do TruLens já lido em profundidade |
| [abduldattijo/ai-slop-detection-reproduction](https://github.com/abduldattijo/ai-slop-detection-reproduction) | abduldattijo | 5 |  | 25/09/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [danilkotelnikov/Arc-Science](https://github.com/danilkotelnikov/Arc-Science) | danilkotelnikov | 4 | MIT | 21/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [Ertugrulmutlu/PDF-Summary](https://github.com/Ertugrulmutlu/PDF-Summary) | Ertugrulmutlu | 4 |  | 28/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [rooneyrulz/stock-research-agent-api](https://github.com/rooneyrulz/stock-research-agent-api) | rooneyrulz | 4 | MIT | 07/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [markrussinovich/refchecker-iclr2026](https://github.com/markrussinovich/refchecker-iclr2026) | markrussinovich | 3 |  | 06/06/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [cswamy/text-2-sql-cove](https://github.com/cswamy/text-2-sql-cove) | cswamy | 3 | MIT | 10/04/2024 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [IsiraSanjanWithana/factscore-nli-verifier-engine](https://github.com/IsiraSanjanWithana/factscore-nli-verifier-engine) | IsiraSanjanWithana | 3 |  | 11/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [CemTitor/turkish-legal-rag-eval](https://github.com/CemTitor/turkish-legal-rag-eval) | CemTitor | 3 |  | 15/12/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [inchwormz/agent-receipts](https://github.com/inchwormz/agent-receipts) | inchwormz | 2 | MIT | 15/07/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [Zangir/SymStep](https://github.com/Zangir/SymStep) | Zangir | 2 | MIT | 30/08/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [lxyeternal/IntelliRadar](https://github.com/lxyeternal/IntelliRadar) | lxyeternal | 2 |  | 18/02/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [fuckbigtech-ai/homestead-memory](https://github.com/fuckbigtech-ai/homestead-memory) | fuckbigtech-ai | 2 | MIT | 01/10/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [Himansh97/custody](https://github.com/Himansh97/custody) | Himansh97 | 2 | MIT | 01/10/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [fisallllll280-code/verbose-engine](https://github.com/fisallllll280-code/verbose-engine) | fisallllll280-code | 2 |  | 21/10/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [MakerCologne/ai-slop-ontology](https://github.com/MakerCologne/ai-slop-ontology) | MakerCologne | 2 | NOASSERTION | 17/11/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [tanishg98/tanker](https://github.com/tanishg98/tanker) | tanishg98 | 2 |  | 10/06/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Nadekoooo/refchecker](https://github.com/Nadekoooo/refchecker) | Nadekoooo | 1 |  | 01/05/2025 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [jonas-r-cloud/RefChecker](https://github.com/jonas-r-cloud/RefChecker) | jonas-r-cloud | 1 | MIT | 24/10/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo; também fora da linguagem Python do robô pedido |
| [ai-in-pm/SelfCheckGPT](https://github.com/ai-in-pm/SelfCheckGPT) | ai-in-pm | 1 | MIT | 02/07/2024 | duplicidade: cópia menor do SelfCheckGPT já lido em profundidade |
| [ryoryon66/variable_prompt_selfcheckgpt](https://github.com/ryoryon66/variable_prompt_selfcheckgpt) | ryoryon66 | 1 | MIT | 14/06/2024 | duplicidade: variação menor do SelfCheckGPT já lido em profundidade |
| [AkhilBarman/Mini-Project](https://github.com/AkhilBarman/Mini-Project) | AkhilBarman | 1 |  | 24/10/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [muhammadshahmirzaman/Multi-tenant-legal-document-RAG-system](https://github.com/muhammadshahmirzaman/Multi-tenant-legal-document-RAG-system) | muhammadshahmirzaman | 1 | Apache-2.0 | 17/09/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [MohammadAsadolahi/Doc-Confirm](https://github.com/MohammadAsadolahi/Doc-Confirm) | MohammadAsadolahi | 1 |  | 17/05/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Supreet37/hallucination-detector](https://github.com/Supreet37/hallucination-detector) | Supreet37 | 1 |  | 20/06/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [utsavsaxena2004/Synapse](https://github.com/utsavsaxena2004/Synapse) | utsavsaxena2004 | 1 |  | 29/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [ChetanYarlagadda/bitcoin-aml-graph-ml](https://github.com/ChetanYarlagadda/bitcoin-aml-graph-ml) | ChetanYarlagadda | 1 | MIT | 18/12/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [barisulusoy/LettuceDetection](https://github.com/barisulusoy/LettuceDetection) | barisulusoy | 1 |  | 28/04/2021 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [gursim211/lettuceDetection](https://github.com/gursim211/lettuceDetection) | gursim211 | 1 |  | 28/06/2023 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [VidhiyaSB/LettuceDetect-Demo](https://github.com/VidhiyaSB/LettuceDetect-Demo) | VidhiyaSB | 1 |  | 18/12/2025 | duplicidade: demonstração derivada do LettuceDetect já lido em profundidade |
| [Thush099/CM3604_CW](https://github.com/Thush099/CM3604_CW) | Thush099 | 1 |  | 29/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Nyasa13/RAGTruth-LettuceDetect-Evaluation](https://github.com/Nyasa13/RAGTruth-LettuceDetect-Evaluation) | Nyasa13 | 0 |  | 14/08/2026 | duplicidade: avaliação derivada do LettuceDetect já lido em profundidade |
| [muhammad-humayun/Hallucination-Detection-RAG](https://github.com/muhammad-humayun/Hallucination-Detection-RAG) | muhammad-humayun | 0 |  | 09/12/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [vigneshganapathi01/groundcheck](https://github.com/vigneshganapathi01/groundcheck) | vigneshganapathi01 | 0 |  | 06/10/2026 | duplicidade: demonstração derivada do LettuceDetect já lido em profundidade |
| [meshalJcheema/hallucination-benchmark-suite](https://github.com/meshalJcheema/hallucination-benchmark-suite) | meshalJcheema | 0 |  | 30/06/2025 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Harshyadav442277/telegraph-factscore](https://github.com/Harshyadav442277/telegraph-factscore) | Harshyadav442277 | 0 | MIT | 08/12/2026 | duplicidade: adaptadores derivados do MiniCheck já lido em profundidade |
| [agungbudisan/refchecker](https://github.com/agungbudisan/refchecker) | agungbudisan | 0 |  | 14/10/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [faizazizan/refchecker](https://github.com/faizazizan/refchecker) | faizazizan | 0 |  | 04/12/2025 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto; também fora da linguagem Python do robô pedido |
| [hagalaz-star/selfcheckgpt-reproduction](https://github.com/hagalaz-star/selfcheckgpt-reproduction) | hagalaz-star | 0 |  | 18/11/2026 | duplicidade: reprodução do SelfCheckGPT já lido em profundidade |
| [sohomx/vectara](https://github.com/sohomx/vectara) | sohomx | 0 |  | 15/11/2023 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [arkajitroy/enterprise-tech-support-agentic-copilot](https://github.com/arkajitroy/enterprise-tech-support-agentic-copilot) | arkajitroy | 0 | Apache-2.0 | 13/11/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [minal-chouhan/Agentic-RAG-System-Production-Ready-End-to-End-AI-Application](https://github.com/minal-chouhan/Agentic-RAG-System-Production-Ready-End-to-End-AI-Application) | minal-chouhan | 0 |  | 21/10/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [kamal-s-bisht/model-collapse-detection](https://github.com/kamal-s-bisht/model-collapse-detection) | kamal-s-bisht | 0 |  | 24/01/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [evadroogleever/Early-Warning-Signals-EWS-for-AMOC-collapse](https://github.com/evadroogleever/Early-Warning-Signals-EWS-for-AMOC-collapse) | evadroogleever | 0 |  | 23/07/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [Annamalai23/LettuceDetect](https://github.com/Annamalai23/LettuceDetect) | Annamalai23 | 0 |  | 13/12/2025 | duplicidade: cópia sem licença clara do LettuceDetect já lido em profundidade |
| [mcabie223/lettucedetection](https://github.com/mcabie223/lettucedetection) | mcabie223 | 0 |  | 16/02/2020 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [archanaharal/RAG-Based-Hallucination-Detection](https://github.com/archanaharal/RAG-Based-Hallucination-Detection) | archanaharal | 0 |  | 04/11/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |
| [code-by-arham/halueval-ragtruth-shortcut-audit](https://github.com/code-by-arham/halueval-ragtruth-shortcut-audit) | code-by-arham | 0 | NOASSERTION | 04/11/2026 | licença sem permissão clara na busca (NOASSERTION) e sem mecanismo central novo para o Anti Surto |
| [SwetaKaman/z-fmn](https://github.com/SwetaKaman/z-fmn) | SwetaKaman | 0 | MIT | 18/10/2026 | irrelevância: plataforma genérica, tutorial, outro domínio ou mecanismo já coberto sem ganho novo |
| [Aishwarya095/Self-Correcting-RAG](https://github.com/Aishwarya095/Self-Correcting-RAG) | Aishwarya095 | 0 |  | 15/12/2026 | licença sem permissão clara na busca (None) e sem mecanismo central novo para o Anti Surto |

Fim do relatório.
