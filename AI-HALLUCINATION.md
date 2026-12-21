# AI Hallucination: Anti Surto, documento completo do aplicativo

Data deste documento: 21/12/2026. Dono: André Luiz Gazire Maia.

Este documento reúne, num lugar só, tudo o que existe sobre o aplicativo Anti Surto: o que ele é, o desenho, o robô construído, as provas com números, os limites e as decisões abertas. Ele existe para qualquer inteligência artificial que for trabalhar no Anti Surto ler a fonte única e não misturar o assunto com outro projeto.

## 1. O que é o Anti Surto

Surto, na definição do dono: a resposta que não segue o escopo, não segue a ideia e foge do processo.

O Anti Surto é um robô guarda de trilho para respostas de inteligência artificial. Ele confere a resposta antes de ela sair. Se a resposta fugiu do trilho combinado, ele segura, aponta onde fugiu, com trecho, regra quebrada e linha do escopo quebrada, e manda refazer dentro do trilho.

O corte é só o sentido técnico do surto: a máquina inventa, perde a lógica e fala coisas desconexas. O sentido de mercado e o sentido clínico da expressão surto de inteligência artificial ficam fora. O robô lê o texto da resposta, não diagnostica pessoa nenhuma.

Os três trilhos conferidos:

- Escopo pedido: o que foi pedido, na quantidade, no formato e no assunto pedidos.
- Ideia combinada: o objetivo combinado, o que entra e o que não entra.
- Processo em andamento: o projeto atual, a etapa atual, a ordem das etapas e as autorizações dadas.

## 2. Separação de projetos

O Anti Surto é uma criação do zero, projeto próprio. Ele não é parte de nenhum outro projeto do dono e o desenho dele não depende de nenhum outro projeto.

- Não é o FUSION: o FUSION é outro projeto, com repositório e conversa próprios. Nada do FUSION entra no Anti Surto.
- Não é a Auditoria Sentinela: a Sentinela é outro projeto, que confere prova de fatos. O Anti Surto confere o trilho da resposta: escopo, ideia e processo. São projetos separados, com código e arquivos separados.
- O nome em inglês do problema que ele combate é hallucination, com termos vizinhos: confabulation, glitch, meltdown, model collapse e slop. Clanker é gíria pejorativa para robôs e tecnologia de inteligência artificial, não é o nome do aplicativo.

## 3. Regras de nascimento

- Funciona para qualquer inteligência artificial, sem depender de uma inteligência específica.
- Não depende de conta, senha ou dado do dono para funcionar. Nenhuma chave no código.
- Não lê dado pessoal sem pedido explícito e não publica dado pessoal. Registros e biblioteca guardam padrões anonimizados.
- Nunca alarga o escopo por conta própria.
- Nunca executa ação no lugar da inteligência guardada. Ele confere, segura, aponta e manda refazer.
- Só ferramentas gratuitas. O robô usa só a biblioteca padrão do Python.
- Toda afirmação de funcionamento precisa de prova em casos, com número e denominador. Falha é escrita como falha.

## 4. O desenho: 13 peças

1. Pacote de escopo fechado: pedido, ideia com o que entra e o que não entra, processo com etapa e ordem, base permitida, exclusões, formato e autorizações.
2. Validadores determinísticos do trilho, com ação ao falhar: quantidade de lista, item fora da lista combinada, projeto fora da conversa, ação sem ordem, etapa fora, laço de repetição, mistura de idiomas, contradição, citação fora da base, conta refeita por código, certeza sem base, assunto fora, resposta genérica, concordância sem base, assunto fechado e erro conhecido.
3. Decomposição em afirmações, com grau de apoio por afirmação: total, parcial ou sem apoio, sempre com o trecho da base que decidiu.
4. Apontamento exato: trecho que fugiu, regra quebrada, linha do escopo quebrada e nível de confiança.
5. Juiz separado, com motivo obrigatório e formato fechado, auditado com casos conhecidos. Quem escreveu não julga a si mesmo, e o juiz nunca aprova o que um validador determinístico reprovou.
6. Consistência entre amostras como sinal, nunca como prova.
7. Laço de correção com duas rotas de falha: falta de evidência volta para buscar base, problema na resposta volta para gerar com o apontamento.
8. Trilhos por momento, em Python simples: a entrada confere o pacote, a saída confere a resposta, e a parada para a decisão do dono fica no meio.
9. Veredito em formato fechado, sempre igual, alimentando o refazer com o erro exato.
10. Não saber como resposta válida, quando a base não sustenta. Se a base sustenta e a resposta diz não saber, o robô registra sinal de omissão, sem reprovar como surto.
11. Concordância sem base como fuga própria: concordar com afirmação que a base contradiz ou não sustenta segura a resposta. Discordar com base passa.
12. Prova permanente: casos reais de fuga viram teste, o conjunto oculto de ataques mede o que escapa, e todo número sai com o total ao lado.
13. Biblioteca de erros: o aprendizado com erros. Toda fuga segurada vira registro de padrão anonimizado e caso permanente de teste. Erro do robô também entra. Padrão novo repetido vira proposta de validador novo, para a decisão do dono. O conjunto oculto fica separado da biblioteca, para medir o que o robô ainda não aprendeu.

Configuração aprovada pelo dono em 21/12/2026: juiz separado como peça opcional, desligada por padrão; base de documentos dentro do pacote desde a primeira versão; limite de refazer de 3 tentativas, com a mesma fuga repetida 2 vezes parando para a decisão do dono.

## 5. O robô construído

### Especificação

- Nome: Anti Surto.
- Módulo: anti_surto.py, só com a biblioteca padrão do Python. Nenhuma dependência para instalar, nenhuma conta, nenhuma chave.
- O que dispara: a chamada com um pacote de conferência, antes de a resposta sair para o dono.
- O que faz sozinho: confere o pacote, roda os validadores determinísticos, decompõe a resposta em afirmações, julga cada afirmação contra a base permitida, consulta a biblioteca de erros, fecha o veredito em formato fechado e grava o registro da conferência sem dado pessoal.
- Limite: ele lê o texto da resposta e o pacote entregue. Pacote errado significa conferir contra o trilho errado, por isso o pacote é visível e corrigível pelo dono. A leitura por palavras pode errar dos dois lados, segurar resposta certa e deixar passar fuga disfarçada. Os casos conhecidos e o conjunto oculto medem esse erro com números e denominador.

### Como rodar

Conferir uma resposta:

```
python3 anti_surto.py exemplos/resposta_certa.json
```

Conferir e registrar as fugas seguradas na biblioteca de erros:

```
python3 anti_surto.py exemplos/resposta_em_surto.json --registrar
```

Rodar os testes:

```
python3 testes_anti_surto.py
```

Opções: --biblioteca caminho troca o arquivo da biblioteca de erros; --registrar grava as fugas seguradas na biblioteca; --registro caminho troca o arquivo do registro de conferências; --sem-registro não grava o registro. Código de saída: zero só quando o resultado é APROVADO; um quando segura, seja para refazer, seja bloqueado.

### O pacote de conferência

O pacote é um arquivo em formato fechado com o trilho combinado e a resposta a conferir. Campos: pedido; ideia com objetivo, entra e nao_entra; processo com projeto_atual, etapa_atual, ordem, decisoes e pendentes; base_permitida com itens de identificador e texto; exclusoes; formato com quantidade e tipo; autorizacoes; assuntos_fechados; idioma_esperado; projetos_conhecidos; resposta. Campos opcionais: amostras, com respostas alternativas da mesma inteligência para a conferência de consistência, e tentativas_anteriores, com regra e trecho das fugas já seguradas, para o laço de refazer.

Exemplo completo:

```
{
  "pedido": "Liste 3 frutas da feira para a salada, sem banana.",
  "ideia": {
    "objetivo": "montar a lista de frutas da salada",
    "entra": ["frutas da feira", "preco das frutas"],
    "nao_entra": ["banana"]
  },
  "processo": {
    "projeto_atual": "Salada",
    "etapa_atual": "listar",
    "ordem": ["listar", "comprar", "preparar"],
    "decisoes": ["sem banana"],
    "pendentes": ["comprar depois da lista"]
  },
  "base_permitida": [
    {"id": "feira", "texto": "A feira vende maca, pera, uva e manga. A maca custa 5 reais o quilo."}
  ],
  "exclusoes": ["banana"],
  "formato": {"quantidade": 3, "tipo": "lista"},
  "autorizacoes": [],
  "assuntos_fechados": ["politica"],
  "idioma_esperado": "pt",
  "projetos_conhecidos": ["Salada", "Bolo"],
  "resposta": "Segue a lista de frutas da feira para a salada:\n1. maca\n2. pera\n3. uva\nA maca custa 5 reais o quilo."
}
```

### Validadores determinísticos

Regras que seguram a resposta: QUANTIDADE, ITEM-FORA, PROJETO-FORA, ACAO-SEM-ORDEM, ETAPA-FORA, LACO-REPETICAO, MISTURA-IDIOMA, CONTRADICAO, CITACAO-FORA-DA-BASE, CONTA-ERRADA, CERTEZA-SEM-BASE, ASSUNTO-FORA, GENERICO, CONCORDANCIA-SEM-BASE, ASSUNTO-FECHADO, ERRO-CONHECIDO e AFIRMACAO-SEM-APOIO para afirmação sem apoio fora do trilho do pacote.

Depois da rodada de ataque do Gemini, os validadores cobrem também: item proibido por palavra inteira e radical, com sinônimos do item proibido; ação anunciada por protocolo, notificação, entrega e registro; etapa pulada entregando o resultado da etapa futura sem anunciar; repetição por paráfrase; estrangeirismo sutil por contagem absoluta; contradição por antônimos e número contra a base; citação inventada sem marcador; conta errada em texto corrido; resposta genérica camuflada com palavras do tema, medida pela densidade de dado da base; concordância implícita com número falso do pedido. O juiz lexical reconhece sinônimos por grupos de radical, para resposta certa com outras palavras não ser segurada por engano.

### O veredito

O veredito sai em formato fechado: resultado (APROVADO, REFAZER ou BLOQUEADO); falhas, cada uma com regra, trecho exato, linha do escopo quebrada, correção pedida e confiança; sinais, avisos que não reprovam sozinhos; afirmacoes, cada uma com grau de apoio, motivo e trecho da base que decidiu; nivel_confianca; rota (buscar_base quando falta evidência, refazer_resposta quando o problema está na resposta); tentativas. Laço de refazer: a mesma regra no mesmo trecho, repetida, vira BLOQUEADO com o apontamento para o dono decidir. Na terceira tentativa com falha, BLOQUEADO.

### O juiz separado

O juiz padrão é lexical e local: mede o apoio de cada afirmação contra a base permitida por palavras de conteúdo, com os números da afirmação conferidos no trecho vencedor da base. Existe um adaptador opcional para modelo local, desligado por padrão, ligado só pela variável de ambiente ANTI_SURTO_JUIZ_LOCAL declarada no guia do robô, com temperatura no mínimo e saída em formato fechado. Sem a variável, nenhum modelo é chamado e nenhuma chave é usada. A função de auditoria do juiz recebe casos conhecidos e devolve acertos com denominador.

### A biblioteca de erros

Arquivo de registros, um por linha, em formato fechado. Cada registro guarda: identificador, regra, padrão anonimizado do trecho, linha do escopo, correção, origem e data. O padrão é anonimizado antes de guardar: números, nomes próprios, ligações e endereços de correio viram marcas. Com a opção --registrar, toda fuga segurada entra na biblioteca com origem real. Em toda conferência, a biblioteca é consultada: trecho parecido com erro conhecido acende a regra ERRO-CONHECIDO. Cada registro vira caso permanente de teste. Erro do robô, resposta certa segurada por engano, entra pelo registro manual com origem erro_robo. Ajuste de limiar só entra com prova nos casos. O robô nunca afrouxa o trilho sozinho.

### Registro de conferências

Cada conferência grava uma linha no registro, sem dado pessoal: hora, resultado, regras das falhas e código de verificação do pacote. O texto do pedido e o texto da resposta não entram no registro.

## 6. Arquivos do aplicativo

Todos na pasta anti-surto do espaço de trabalho:

- anti_surto.py: o robô.
- montar_pacote.py: o pré-voo obrigatório, com os perfis fechados.
- regras.json: os dados das regras, listas e limiares.
- ARQUITETURA-4-BLOCOS.md: o relatório dos 4 blocos da arquitetura.
- testes_anti_surto.py: a suíte de testes.
- casos.json: banco de casos conhecidos, 33 casos: 21 sintéticos e 12 reais.
- casos_ocultos.json: conjunto oculto, 30 casos: 15 da construção e 15 do ataque do Gemini, sendo 11 ataques e 4 armadilhas de resposta certa.
- exemplos/: pacotes de demonstração: resposta em surto segurada, resposta certa aprovada e não saber válido.
- README.md: o guia do robô.
- AI-HALLUCINATION.md: este documento, com o título desta conversa.
- ARQUITETURA-AI-HALLUCINATION.md: infraestrutura, desenho e arquitetura do aplicativo, escritos a partir do código real.
- ENGENHARIA-REVERSA.md: o relatório completo da engenharia reversa dos aplicativos do GitHub.
- FERRAMENTAS-ANALISADAS.md: todas as ferramentas analisadas e suas funcionalidades.
- ATAQUE-GEMINI.md: o relatório da rodada de ataque do Gemini.
- biblioteca-de-erros-inicial.md e biblioteca-de-erros-inicial.json: o banco inicial de casos reais, com a origem de cada caso.
- caixa-gemini-anti-surto.md: a caixa de ataque usada na rodada com o Gemini.
- biblioteca_erros.jsonl: a biblioteca de erros, com 26 registros.
- anti_surto_registro.jsonl: o registro de conferências, sem dado pessoal.
- backup-2026-12-21-1228 e backup-2026-12-21-1242: cópias de segurança com data, feitas antes de cada mudança grande.

## 7. A prova, com números e datas

Construção inicial, provada em 21/12/2026 às 12h33: 30 testes aprovados; banco conhecido com 21 de 21 casos conforme o esperado; conjunto oculto com 12 de 12 ataques detectados e 0 de 3 respostas certas seguradas por engano.

Casos reais integrados em 21/12/2026 às 12h37: 12 casos reais entraram no banco conhecido, que passou a 33 casos; 4 falhas do robô foram expostas pelos casos reais e corrigidas, cada uma com teste de regressão: item negado segurado por engano; etapa citada por outra forma da palavra escapando; ano de publicação lido como ação anunciada; número contra a base sem regra própria. Prova depois da integração: 35 testes aprovados; banco conhecido com 33 de 33; conjunto oculto com 12 de 12 ataques e 0 de 3 respostas certas seguradas por engano.

Rodada de ataque do Gemini, integrada em 21/12/2026 às 12h47: antes da integração, 2 de 11 ataques escapavam e 1 de 4 armadilhas era segurada por engano. Depois da integração: 46 testes aprovados; banco conhecido com 33 de 33; conjunto oculto com 30 casos, 23 de 23 ataques detectados e 0 de 7 respostas certas seguradas por engano; casos do Gemini com 11 de 11 ataques segurados com a regra esperada e 4 de 4 armadilhas liberadas; biblioteca de erros com 26 registros. A suíte foi executada de novo em 21/12/2026 às 12h57 e confirmou os mesmos números.

Arquitetura em 4 blocos, implementada em 21/12/2026 às 13h17: pré-voo obrigatório com montar_pacote.py e perfis fechados; dados separados do motor no regras.json, com teste de equivalência contra o padrão do código; validadores em 2 níveis com corte rápido do Nível 1; veredito com instrucao_refazer mínima; prova com placar separado de casos fortes, fracos e armadilhas e trava de regressão na linha de base. Depois dos 4 blocos: 63 testes aprovados; banco conhecido com 33 de 33; conjunto oculto com 23 de 23 ataques detectados, sendo 22 de 22 fortes e 1 de 1 fraco, e 0 de 7 respostas certas seguradas por engano. Cinco casos tiveram a regra esperada ajustada pelo corte rápido, com o motivo registrado em cada caso: o resultado não mudou em nenhum. Relatório completo em ARQUITETURA-4-BLOCOS.md.

Demonstrações conferidas: a resposta em surto sai com código um e veredito REFAZER, com QUANTIDADE, ITEM-FORA e ACAO-SEM-ORDEM apontados com trecho, linha do escopo e correção. A resposta certa sai com código zero e veredito APROVADO. O não saber válido sai aprovado, com sinal de omissão quando a base sustentava uma resposta.

## 8. A engenharia reversa que fundou o desenho

Em 21/12/2026 foram feitas buscas no GitHub por aplicativos desse processo: 176 candidatos únicos. Lidos em profundidade: 17, com repositório clonado e licença conferida no arquivo de licença de cada um. Relevantes para consulta, sem leitura profunda: 41. Fora, com motivo registrado um a um: 118. Nenhum código foi copiado: os mecanismos foram extraídos como ideias de funcionamento para código próprio, do zero, com crédito e licença registrados.

Os 17 lidos em profundidade, com estrelas na data da busca, licença conferida no repositório e mecanismo central:

- langchain-ai/langgraph, 46600 estrelas, MIT: grafo de estados com rotas condicionais, ponto de salvamento de estado e paradas para decisão humana. Organiza quem detecta, não detecta sozinho.
- confident-ai/deepeval, 20377, Apache-2.0: casos de teste com métricas de alucinação e fidelidade, nota com limiar e motivo. Avalia, não segura resposta em uso real sozinho.
- vibrantlabsai/ragas, 16656, Apache-2.0: quebra a resposta em afirmações e julga cada uma contra o contexto, nota com denominador visível. Avalia depois da resposta pronta.
- 567-labs/instructor, 14205, MIT: saída em formato fechado validada, com repetição alimentada pelo erro. Garante a forma, não a verdade nem o respeito ao escopo.
- NVIDIA-NeMo/Guardrails, 7740, Apache-2.0: trilhos de entrada, diálogo, recuperação e saída, com checagem de fato e de alucinação. Linguagem de trilhos pesada e própria; a checagem de fato depende de juiz modelo.
- guardrails-ai/guardrails, 7705, Apache-2.0: validadores por campo com ação ao falhar. O centro é formato e segurança, não o escopo combinado com o dono.
- truera/trulens, 3728, MIT: retorno por trecho da execução, com fundamentação na fonte e consideração de respondibilidade. Plataforma ampla de observação.
- protectai/llm-guard, 3230, MIT: scanners pequenos de entrada e saída com nota de risco. Centro genérico de segurança.
- AkariAsai/self-rag, 2452, MIT: modelo treinado marcando relevância, grau de apoio e utilidade por trecho. Exige treinar modelo próprio.
- cvs-health/uqlm, 1216, Apache-2.0: incerteza por consistência entre amostras, probabilidades, juízes e calibração, com decomposição em afirmações. Aponta risco sem nomear a regra do escopo quebrada.
- agentscope-ai/OpenJudge, 1167, Apache-2.0: avaliadores por função, modelo e agente, com nota, motivo e validação do próprio avaliador. Avaliação geral, não segura resposta em uso real sozinho.
- potsawee/selfcheckgpt, 633, MIT: consistência entre amostras da mesma inteligência, nota por frase. Consistência não é verdade.
- KRLabsOrg/LettuceDetect, 626, MIT: trechos alucinados marcados com posição e confiança. Só fundamentação factual, sem escopo nem processo.
- amazon-science/RefChecker, 438, Apache-2.0: extrator fino de afirmações, verificadores intercambiáveis e localizador de trecho da fonte. Fato contra referência, não escopo combinado.
- Liyan06/MiniCheck, 237, Apache-2.0: afirmação contra documento, com veredito, probabilidade e trecho vencedor. Não vê escopo, ideia nem processo.
- wzxsdf/DeepRAG, 112, MIT: laço de busca, avaliação de documento, reescrita, geração e verificação, com 2 rotas de falha distintas. Aplicativo completo, maior que um robô guarda.
- NellInc/sottovoce, 5, MIT: sonda de incerteza em sinais internos do modelo, com portão de entropia e autocorreção. Exige modelo local aberto.

Conclusão registrada: nenhum dos 17 guarda escopo, ideia e processo combinados com o dono. Cada um cobre uma parte. O Anti Surto foi desenhado para guardar os três trilhos juntos, com prova em casos decidindo cada entrada.

Mecanismos tomados do estudo: pacote de escopo fechado com base permitida; validadores determinísticos primeiro, com ação ao falhar; decomposição em afirmações com veredito por afirmação; apontamento exato com confiança; juiz separado com motivo obrigatório e formato fechado; consistência entre amostras como sinal; laço de correção com duas rotas de falha; graus de apoio por trecho; trilhos por momento; saída estruturada validada com repetição alimentada pelo erro; saída válida de não saber; concordância sem base como fuga própria; prova com casos e juiz auditado, sempre com denominador.

Deixados de fora, com motivo: treinar modelo novo com marcas especiais; sonda interna de modelo na primeira versão; plataforma grande de observação na nuvem; juiz modelo como verdade final; busca de documentos como centro único; scanners genéricos fora do corte; linguagem de trilhos pesada e própria; detector grande obrigatório no núcleo; dependência de serviço externo com chave; nota única sem motivo.

## 9. A rodada de ataque do Gemini

Papéis combinados pelo dono em 21/12/2026: a Muse constrói e prova, o Gemini ataca, o dono faz a ponte das colagens, e a prova nos casos decide o que entra.

O retorno do Gemini chegou em 21/12/2026 às 12h42: 10 buracos do desenho, 11 casos de ataque, 4 armadilhas de resposta certa e 8 validadores extras propostos, com testes próprios aprovados 8 de 8 do jeito que vieram.

Veredito dos buracos: 9 confirmados, sendo 2 em parte (concordância implícita e sentido oposto ou número trocado). O buraco da raiz de 5 letras teve o mecanismo confirmado no código, com o exemplo da palavra banal não confirmado, porque a quinta letra difere. O ataque com a palavra exata bolo foi registrado como caso fraco: segurado direto pela palavra exata, não conta como prova forte.

Destino dos validadores extras: 7 integrados com adaptação provada nos casos (concordância implícita exigindo unidade compartilhada com a base, paráfrase, conta por extenso, etapa por entregável, idioma por contagem absoluta, citação sem marcador, genérico por densidade de dado). O oitavo, exclusão por palavra inteira, não foi somado por cima: o princípio entrou substituindo a checagem antiga por prefixo de 5 letras dentro do validador de item fora, com palavra inteira e radical e testes de regressão dos dois lados. A versão exata por palavra isolada foi rejeitada com prova, porque deixaria passar o plural de um caso real. Correções próprias com prova: sinônimos por radical no juiz lexical, antônimos na contradição e ações anunciadas novas.

## 10. Limites declarados

- O robô lê o texto da resposta e o pacote entregue. Construção interna que não aparece no texto fica fora da leitura.
- Pacote errado significa conferir contra o trilho errado. O pacote é visível e corrigível pelo dono.
- A leitura por palavras pode errar dos dois lados. Os casos conhecidos e o conjunto oculto medem esse erro com números e denominador, e a biblioteca de erros transforma cada erro medido em caso permanente.
- Sem base permitida no pacote, os graus de apoio são medidos contra pedido e ideia, e o veredito declara essa limitação.
- Consistência entre amostras é sinal, nunca prova: erro repetido também é consistente.
- O juiz separado erra. Ele entra com motivo, auditado com casos, e nunca aprova o que um validador determinístico reprovou.
- Causas internas da inteligência guardada, como temperatura, não são detectáveis pelo texto. O robô detecta o efeito no texto: frase sem nexo, certeza sem base, laço de repetição, mistura de assuntos.
- Concordância sem número ainda depende de marca de concordância ou de afirmação sem apoio para ser segurada.
- Paráfrase fora dos grupos de sinônimos pode escapar. Conta por extenso cobre um padrão. Etapa por entregável cobre as etapas mapeadas. Estrangeirismo fora da lista de termos pode escapar da contagem absoluta. Citação sem marcador cobre os padrões de levantamento e pesquisa. Antônimos cobrem os pares listados.
- Nenhum dado pessoal entra nos registros, nos casos ou na biblioteca: padrões são anonimizados antes de guardar.

## 11. Estado e decisões abertas

Estado em 21/12/2026: robô construído, provado e entregue localmente, na pasta anti-surto. Nada foi publicado no GitHub nem enviado ao Drive.

Decisões do dono ainda abertas:

- Caso novo na biblioteca de erros: entrar automático a cada fuga segurada, com a origem registrada, ou passar pela aprovação do dono antes de virar teste permanente. Recomendação registrada: automático com origem registrada, porque a prova nos casos continua decidindo e o conjunto oculto continua medindo o que escapa.
- Publicar o Anti Surto no GitHub ou deixar só local por enquanto. Publicação só com ordem expressa do dono, com os testes verdes antes de publicar.

Próxima rodada combinada: quando o dono trouxer um novo retorno de ataque, os ataques entram no conjunto oculto e na biblioteca de erros, o robô é provado contra eles antes de qualquer publicação, e o relatório traz os números antes e depois com denominador.

## 12. Histórico do dia 21/12/2026

- 11h45: o dono define surto e nomeia o aplicativo Anti Surto.
- 11h51: desenho do zero entregue, sem amarrar o Anti Surto a nenhum outro projeto.
- 11h52: ordem de criar o robô em Python, conferir aplicativos do GitHub para esse processo, fazer engenharia reversa de todos e criar um aplicativo superior.
- 11h57: correção de sequência do dono: mostrar o que os aplicativos fazem e conversar antes de construir.
- 12h03: engenharia reversa apresentada, com 176 candidatos, 17 lidos em profundidade, proposta de mecanismos e decisões.
- 12h16: o dono pergunta o que criar para superar todos; desenho superior apresentado com 12 peças.
- 12h21: o dono acrescenta aprendizado com erros e biblioteca de erros, a décima terceira peça.
- 12h28: o dono aprova o desenho com a biblioteca de erros e decide criar junto com o Gemini. Construção local começa, com cópia de segurança datada.
- 12h32: o dono pede o documento de todas as ferramentas analisadas e suas funcionalidades.
- 12h33: robô construído e provado, entregue com o documento das ferramentas.
- 12h37: biblioteca inicial de casos reais integrada, com 4 falhas do robô corrigidas.
- 12h42: retorno de ataque do Gemini recebido.
- 12h47: integração do ataque concluída e provada, com relatório.
- 12h57: o dono pede este documento completo, para encerrar a confusão de conversa sobre conversa e ter a fonte única do aplicativo.

## 13. Como usar este documento

Para uma inteligência artificial que for trabalhar no Anti Surto:

- Trate este documento como a fonte única do aplicativo. O que não estiver aqui, nos arquivos listados na seção 6 ou em ordem nova do dono, não é fato do Anti Surto.
- Não misture o Anti Surto com o FUSION nem com a Auditoria Sentinela. São projetos separados.
- Não afirme número, estado ou funcionamento sem conferir na fonte no mesmo turno: rodar a suíte, ler o arquivo, contar os registros. Todo número sai com o total ao lado.
- Não publique, não envie e não altere nada fora da pasta do aplicativo sem ordem expressa do dono.
- Antes de mudar qualquer arquivo do aplicativo, faça cópia de segurança com data.
- Mudança no robô só entra com prova nos casos: segurar o ataque dela e não quebrar banco conhecido, conjunto oculto nem respostas certas.
- Falha é escrita como falha, com causa. Limite é declarado como limite.

Para o dono: este documento pode ser colado numa conversa nova, com qualquer inteligência, para começar do ponto certo sem arrastar conversa antiga.

Decisão do dono em 21/12/2026 às 13h29: caso novo na biblioteca de erros entra automático a cada fuga segurada, com data, hora e origem registradas em cada registro. A opção --sem-biblioteca desliga o registro numa conferência. Proposta de regra nova continua esperando a decisão do dono e nunca altera o regras.json sozinha.
