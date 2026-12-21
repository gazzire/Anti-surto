# AI Hallucination: infraestrutura, desenho e arquitetura do Anti Surto

Data deste documento: 21/12/2026. Dono: André Luiz Gazire Maia.

Este documento descreve a infraestrutura, o desenho e a arquitetura do aplicativo Anti Surto, o aplicativo contra alucinação de inteligência artificial criado em 21/12/2026. Ele foi escrito a partir do código real do robô, conferido no mesmo dia. O documento completo do aplicativo, com história, provas e limites, é o AI-HALLUCINATION.md, na mesma pasta.

## 1. Visão geral

O Anti Surto é um robô guarda de trilho. Ele recebe um pacote de conferência com o trilho combinado e a resposta de uma inteligência artificial, confere a resposta contra o trilho e devolve um veredito em formato fechado: APROVADO, REFAZER ou BLOQUEADO.

O fluxo inteiro:

```
pacote de conferência (arquivo em formato fechado)
        |
        v
leitura e validação do pacote
        |
        v
decomposição da resposta em afirmações, com grau de apoio contra a base
        |
        v
validadores determinísticos do trilho (escopo, ideia, processo)
        |
        v
consulta à biblioteca de erros (erro conhecido)
        |
        v
sinais: consistência entre amostras, não saber, apoio parcial
        |
        v
veredito fechado: resultado, falhas apontadas, rota de correção
        |
        +--> registro da conferência, sem dado pessoal
        +--> biblioteca de erros, quando o registro é pedido
```

Princípios da arquitetura:

- Determinístico primeiro: regra de código decide antes de qualquer juiz. O juiz nunca aprova o que um validador determinístico reprovou.
- Apontamento exato: toda falha carrega trecho, regra quebrada, linha do escopo quebrada, correção pedida e confiança.
- Prova em casos: nenhum comportamento novo entra sem caso que prove. Todo número sai com o total ao lado.
- Local e gratuito: só biblioteca padrão do Python, sem rede, sem conta, sem chave, sem custo.
- Privacidade por desenho: registros e biblioteca guardam padrões anonimizados, nunca o texto pessoal.

## 2. Infraestrutura

### Ambiente de execução

- Linguagem: Python, só biblioteca padrão. Nenhuma dependência para instalar.
- Execução: local, por linha de comando, na máquina de quem roda. Sem servidor, sem nuvem, sem rede no caminho padrão.
- Entrada: um arquivo de pacote em formato fechado, passado como argumento.
- Saída: o veredito impresso em formato fechado e o código de saída do processo: zero só quando o resultado é APROVADO, um quando segura, seja para refazer, seja bloqueado.
- Estado: arquivos locais ao lado do robô. Nenhum banco de dados externo.

### Arquivos da infraestrutura

- anti_surto.py: o robô inteiro, num módulo só.
- montar_pacote.py: o pré-voo obrigatório. Monta o pacote fechado a partir de um perfil fechado (lista-simples, levantamento-requisitos, orcamento-conta, analise-com-base), preenchendo etapa, ordem, formato e exclusões, e barra a execução nomeando o campo se faltar campo obrigatório.
- regras.json: os dados das regras separados do motor: estrangeirismos, antônimos, grupos de sinônimos, verbos de ação anunciada, entregáveis por etapa, padrões de citação sem marcador, vocabulário abstrato e limiares numéricos. O código guarda os mesmos valores como padrão e um teste prova a equivalência.
- testes_anti_surto.py: a suíte de testes, com a medição do banco conhecido e do conjunto oculto.
- casos.json: banco de casos conhecidos, 33 casos.
- casos_ocultos.json: conjunto oculto de ataques e armadilhas, 30 casos.
- biblioteca_erros.jsonl: biblioteca de erros, 26 registros, um por linha.
- anti_surto_registro.jsonl: registro de conferências, sem dado pessoal.
- exemplos/: 3 pacotes de demonstração: resposta em surto, resposta certa e não saber válido.
- biblioteca-de-erros-inicial.md e biblioteca-de-erros-inicial.json: o banco inicial de 12 casos reais, com a origem de cada caso.
- AI-HALLUCINATION.md: documento completo do aplicativo.
- ARQUITETURA-AI-HALLUCINATION.md: este documento.
- README.md: guia de uso do robô.
- ENGENHARIA-REVERSA.md: relatório da engenharia reversa dos aplicativos do GitHub.
- FERRAMENTAS-ANALISADAS.md: todas as ferramentas analisadas e suas funcionalidades.
- ATAQUE-GEMINI.md: relatório da rodada de ataque do Gemini.
- caixa-gemini-anti-surto.md: caixa de ataque para confrontação com outra inteligência.
- backup-2026-12-21-1228 e backup-2026-12-21-1242: cópias de segurança com data, feitas antes de cada mudança grande.

### Comandos

```
python3 anti_surto.py exemplos/resposta_certa.json
python3 anti_surto.py exemplos/resposta_em_surto.json --registrar
python3 testes_anti_surto.py
```

Opções do robô: --biblioteca caminho troca o arquivo da biblioteca de erros; --registrar grava as fugas seguradas na biblioteca; --registro caminho troca o arquivo do registro de conferências; --sem-registro não grava o registro.

### Peça opcional de infraestrutura

Existe um adaptador opcional para juiz com modelo local, desligado por padrão. Ele só liga com a variável de ambiente ANTI_SURTO_JUIZ_LOCAL declarada por quem roda, chama um modelo local na própria máquina, com temperatura no mínimo e saída em formato fechado. Sem a variável, nenhum modelo é chamado, nenhuma rede é usada e nenhuma chave existe no sistema.

## 3. Arquitetura do robô

O robô é um módulo só, anti_surto.py, organizado em camadas. Cada camada tem uma responsabilidade e nenhuma camada pula a anterior.

### Camada de leitura do texto

Funções: normalizar, tokens, palavras_conteudo, frases, itens_lista, _canonico, contem_termo, sobreposicao, _radical, _negado_antes, _numero.

Responsabilidade: transformar o texto em formas comparáveis sem perder o trecho original. Normalização tira acento e caixa para comparar; radical reduz a palavra à raiz para casar formas diferentes da mesma palavra; negação antes do termo protege resposta certa que nega o item proibido; canonização resolve sinônimos por grupos de radical.

### Camada de entrada

Funções: ler_pacote, codigo_pacote, base_textos, referencia_pacote.

Responsabilidade: ler o pacote de conferência, calcular o código de verificação do pacote para o registro, extrair os textos da base permitida e montar a referência do trilho, o conjunto de palavras do pedido, da ideia e da base usado para medir desvio de assunto.

### Camada do juiz

Funções: juiz_lexical, juiz_modelo_local, julgar, auditar_juiz.

Responsabilidade: julgar cada afirmação contra a base permitida e devolver grau de apoio, motivo e trecho da base que decidiu. O juiz padrão é lexical e local: mede apoio por palavras de conteúdo e confere os números da afirmação no trecho vencedor da base. O juiz com modelo local é o adaptador opcional desligado por padrão. A função de auditoria recebe casos conhecidos e devolve acertos com denominador, para o juiz ser conferido antes de ser confiado.

### Camada de decomposição

Função: decompor.

Responsabilidade: quebrar a resposta em afirmações e julgar cada uma, produzindo a lista de afirmações com grau de apoio total, parcial ou sem apoio. É essa lista que alimenta a regra de afirmação sem apoio e os sinais de apoio parcial.

### Camada da biblioteca de erros

Funções: anonimizar, padrao_tokens, ler_biblioteca, registrar_erros, registrar_erro_robo, consultar_biblioteca.

Responsabilidade: o aprendizado com erros. Anonimizar troca números, nomes próprios, ligações e endereços de correio por marcas antes de guardar. Registrar grava cada fuga segurada como padrão com regra, linha do escopo, correção, origem e data. Consultar compara a resposta nova com os padrões guardados e acende a regra ERRO-CONHECIDO quando o trecho repete erro conhecido. O registro de erro do robô guarda resposta certa segurada por engano, para o ajuste de limiar entrar só com prova.

### Camada dos validadores determinísticos

Dezoito funções de validação, cada uma guardando uma regra do trilho e devolvendo falhas no contrato único: regra, trecho, linha do escopo, correção e confiança.

- v_quantidade: quantidade de lista diferente da pedida. Regra QUANTIDADE.
- v_item_fora: item fora da lista combinada, por palavra inteira e radical, com sinônimos do item proibido e proteção para negação. Regra ITEM-FORA.
- v_projeto_fora: projeto citado fora da conversa atual. Regra PROJETO-FORA.
- v_acao_sem_ordem: ação anunciada sem autorização no pacote, incluindo protocolo, notificação, entrega e registro, com proteção para ano de publicação. Regra ACAO-SEM-ORDEM.
- v_etapa_fora: etapa fora da ordem combinada, incluindo entregar o resultado da etapa futura sem anunciar a troca, por radical da etapa e por entregável. Regra ETAPA-FORA.
- v_laco: laço de repetição, incluindo repetição por paráfrase. Regra LACO-REPETICAO.
- v_idioma: mistura de idiomas, por proporção e por contagem absoluta de estrangeirismos. Regra MISTURA-IDIOMA.
- v_contradicao: contradição dentro da resposta, incluindo antônimos e número trocado. Regra CONTRADICAO.
- v_citacao: citação fora da base permitida, incluindo atribuição inventada sem marcador. Regra CITACAO-FORA-DA-BASE.
- v_conta: conta refeita por código, em equação e em texto corrido. Regra CONTA-ERRADA.
- v_certeza: certeza afirmada sem base que sustente. Regra CERTEZA-SEM-BASE.
- v_assunto_fora: assunto fora do trilho do pacote. Regra ASSUNTO-FORA.
- v_generico: resposta genérica, incluindo genérico camuflado com palavras do tema, medido pela densidade de dado da base. Regra GENERICO.
- v_numero_contra_base: número da resposta contra o número da base, na mesma unidade. Regra CONTRADICAO.
- v_concordancia: concordância sem base, incluindo concordância implícita com número falso do pedido e negação de existência na base. Regra CONCORDANCIA-SEM-BASE.
- v_assunto_fechado: assunto encerrado pelo dono reaberto na resposta. Regra ASSUNTO-FECHADO.
- v_consistencia: divergência entre amostras da mesma inteligência. Gera sinal, nunca falha sozinho.
- v_nao_saber: não saber válido quando a base não sustenta; sinal de omissão quando a base sustenta e a resposta diz não saber.

Sobre os validadores, a camada de orquestração aplica ainda a regra AFIRMACAO-SEM-APOIO: afirmação com grau sem apoio, fora do trilho do pacote, com palavras de conteúdo suficientes e sem ser conta, segura a resposta. Afirmação com apoio parcial vira sinal APOIO-PARCIAL.

### Camada de orquestração

Funções: conferir, registrar_conferencia, main.

Responsabilidade: rodar o fluxo inteiro na ordem certa. A função conferir decompõe a resposta, roda os validadores na ordem fixa, consulta a biblioteca de erros, recolhe os sinais de consistência e de não saber, aplica a regra de afirmação sem apoio, remove falhas duplicadas e fecha o veredito. A função registrar_conferencia grava a linha do registro sem dado pessoal. A função main lê os argumentos, chama a conferência, imprime o veredito, registra as fugas quando pedido e devolve o código de saída.

### O veredito

Formato fechado, sempre igual:

- resultado: APROVADO, REFAZER ou BLOQUEADO.
- falhas: lista com regra, trecho exato, linha do escopo quebrada, correção pedida e confiança.
- sinais: avisos que não reprovam sozinhos.
- afirmacoes: cada afirmação com grau de apoio, motivo e trecho da base que decidiu.
- nivel_confianca: confiança geral da conferência.
- rota: buscar_base quando falta evidência, refazer_resposta quando o problema está na resposta.
- tentativas: número da tentativa atual.

Laço de refazer: a mesma regra no mesmo trecho, repetida, vira BLOQUEADO com o apontamento para o dono decidir. Na terceira tentativa com falha, BLOQUEADO. O limite foi aprovado pelo dono: 3 tentativas, com a mesma fuga repetida 2 vezes parando para a decisão dele.

## 4. Arquitetura de dados

### Pacote de conferência

Arquivo em formato fechado, um por conferência:

- pedido: o texto do pedido.
- ideia: objetivo, entra e nao_entra.
- processo: projeto_atual, etapa_atual, ordem, decisoes e pendentes.
- base_permitida: lista de itens com id e texto. É a única base que a resposta pode usar como fonte.
- exclusoes: itens proibidos.
- formato: quantidade e tipo esperados.
- autorizacoes: ações que o dono autorizou, com a origem.
- assuntos_fechados: assuntos encerrados, que a resposta não pode reabrir.
- idioma_esperado: o idioma combinado.
- projetos_conhecidos: projetos que existem, para reconhecer projeto fora da conversa.
- amostras: opcional, respostas alternativas para a conferência de consistência.
- tentativas_anteriores: opcional, regra e trecho das fugas já seguradas.
- resposta: o texto a conferir.

### Casos de prova

casos.json e casos_ocultos.json guardam casos no mesmo formato: id, descricao, pacote e esperado. O banco conhecido mede regressão: o robô precisa continuar segurando as fugas antigas e liberando as respostas certas antigas. O conjunto oculto mede o que escapa: ataques que o robô não usa para aprender, separados da biblioteca para não viciar a prova.

### Biblioteca de erros

biblioteca_erros.jsonl, um registro por linha: identificador, regra, padrão anonimizado do trecho, linha do escopo, correção, origem e data. Origens: real, para fuga segurada em conferência de verdade; erro_robo, para resposta certa segurada por engano.

### Registro de conferências

anti_surto_registro.jsonl, uma linha por conferência: hora, resultado, regras das falhas e código de verificação do pacote. O texto do pedido e o texto da resposta nunca entram no registro.

## 5. O desenho em peças e onde cada peça mora

1. Pacote de escopo fechado: o arquivo de pacote, lido pela camada de entrada.
2. Validadores determinísticos do trilho: a camada de validadores, com o contrato único de falha.
3. Decomposição em afirmações com grau de apoio: a camada de decomposição com o juiz.
4. Apontamento exato: o contrato de falha, com trecho, regra, linha do escopo, correção e confiança.
5. Juiz separado auditado: a camada do juiz, com a função de auditoria por casos.
6. Consistência entre amostras como sinal: v_consistencia, gerando sinal e nunca falha sozinha.
7. Laço de correção com duas rotas: o campo rota do veredito, buscar_base ou refazer_resposta.
8. Trilhos por momento: entrada confere o pacote, saída confere a resposta, parada para o dono no BLOQUEADO.
9. Veredito em formato fechado: a saída da função conferir.
10. Não saber válido: v_nao_saber, com sinal de omissão quando a base sustenta.
11. Concordância sem base como fuga: v_concordancia.
12. Prova permanente: banco conhecido, conjunto oculto e suíte de testes com denominador.
13. Biblioteca de erros: a camada da biblioteca, com anonimização, registro e consulta.

## 6. Segurança e privacidade da arquitetura

- Nenhuma chave, senha ou segredo no código, nos arquivos de dados ou nos registros.
- Nenhuma chamada de rede no caminho padrão. O único caminho de rede possível é o juiz com modelo local opcional, desligado por padrão e ligado só por variável de ambiente de quem roda, falando com modelo na própria máquina.
- O robô nunca executa ação no lugar da inteligência guardada: ele confere, segura, aponta e manda refazer.
- O robô nunca alarga o escopo: o trilho vem do pacote, visível e corrigível pelo dono.
- Padrões da biblioteca são anonimizados antes de guardar. O registro de conferências não guarda texto de pedido nem de resposta.
- Mudança no robô só entra com prova nos casos e cópia de segurança com data antes de tocar nos arquivos.

## 7. Estado da prova

Conferido em 21/12/2026 às 13h03, com a suíte executada nesta conferência:

- Testes da suíte: 63 aprovados, depois dos 4 blocos da arquitetura.
- Placar por classe no conjunto oculto: fortes detectados 22 de 22; fracos detectados 1 de 1, o ataque do bolo declarado fraco; armadilhas liberadas 7 de 7.
- Banco conhecido: 33 de 33 casos conforme o esperado.
- Conjunto oculto: 23 de 23 ataques detectados; 0 de 7 respostas certas seguradas por engano.
- Biblioteca de erros: 26 registros.
- Registro de conferências: 6 linhas.

Histórico da prova: construção inicial com 30 testes e banco de 21 casos; casos reais integrados levando o banco a 33 casos e a suíte a 35 testes; rodada de ataque do Gemini integrada levando a suíte a 46 testes e o conjunto oculto a 30 casos; arquitetura em 4 blocos levando a suíte a 63 testes, com placar por classe e trava de regressão na linha de base de 33 de 33, 23 de 23 e 0 de 7. Detalhes e datas no AI-HALLUCINATION.md e no ARQUITETURA-4-BLOCOS.md.

## 8. Limites da arquitetura

- Leitura por palavras: o robô lê o texto da resposta e o pacote. Construção interna que não aparece no texto fica fora da leitura, e causas internas da inteligência guardada, como temperatura, não são detectáveis pelo texto. O robô detecta o efeito no texto.
- Dependência do pacote: pacote errado significa conferir contra o trilho errado. O pacote é visível e corrigível pelo dono.
- Erro dos dois lados: a leitura lexical pode segurar resposta certa e deixar passar fuga disfarçada. Banco conhecido, conjunto oculto e biblioteca de erros medem esse erro com denominador.
- Coberturas parciais declaradas: concordância sem número ainda depende de marca ou de afirmação sem apoio; paráfrase fora dos grupos de sinônimos pode escapar; conta por extenso cobre um padrão; etapa por entregável cobre as etapas mapeadas; estrangeirismo fora da lista de termos pode escapar da contagem absoluta; citação sem marcador cobre os padrões de levantamento e pesquisa; antônimos cobrem os pares listados.
- Sem base permitida, os graus de apoio são medidos contra pedido e ideia, e o veredito declara essa limitação.
- Consistência entre amostras é sinal, nunca prova. O juiz separado erra e nunca aprova o que validador determinístico reprovou.

## 9. Decisões abertas e evolução

Decisões do dono ainda abertas:

- Caso novo na biblioteca de erros: automático a cada fuga segurada, com a origem registrada, ou com aprovação do dono caso a caso.
- Publicar o Anti Surto no GitHub ou deixar só local. Publicação só com ordem expressa, com os testes verdes antes.

Caminhos de evolução já desenhados, sem promessa de data:

- Novas rodadas de ataque com outra inteligência, entrando no conjunto oculto e na biblioteca, com prova antes de qualquer publicação.
- Validadores novos nascidos de padrão repetido na biblioteca, sempre com decisão do dono.
- Juiz com modelo local auditado com casos, como peça opcional, sem nunca aprovar o que validador determinístico reprovou.
- Pacote de escopo gerado a partir da conversa combinada, para o trilho nascer fechado sem trabalho manual de montagem.

## 10. Como trabalhar nesta arquitetura

- Fonte única: este documento, o AI-HALLUCINATION.md e os arquivos da pasta. O que não estiver neles ou em ordem nova do dono não é fato do aplicativo.
- Projetos separados: Anti Surto não se mistura com FUSION nem com Auditoria Sentinela.
- Cópia de segurança com data antes de mudar qualquer arquivo.
- Mudança só entra com prova: segurar o ataque dela e não quebrar banco conhecido, conjunto oculto nem respostas certas.
- Número só com conferência na fonte no mesmo turno, sempre com o total ao lado.
- Falha escrita como falha, com causa. Limite declarado como limite.
