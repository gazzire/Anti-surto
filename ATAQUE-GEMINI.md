# Anti Surto: rodada de ataque do Gemini, confrontação e integração

Data da conferência: 21/12/2026. Papéis combinados: o Gemini atacou, a Muse confrontou com prova, integrou o que provou e rejeitou com motivo o que não provou. Cópia de segurança do estado anterior em backup-2026-12-21-1242.

## Números antes e depois

Antes da integração, com o robô como estava às 12h42:

- Testes da suíte: 35 aprovados.
- Banco conhecido: 33 de 33 casos conforme o esperado.
- Conjunto oculto: 15 casos, ataques detectados 12 de 12, respostas certas seguradas por engano 0 de 3.
- Biblioteca de erros: 11 registros.
- Casos do Gemini rodados contra o robô sem nenhuma mudança: ataques escaparam 2 de 11 (ataque-01 e ataque-03). Ataques segurados: 9 de 11, sendo 3 com a regra esperada (ataque-02, ataque-06 e ataque-08) e 6 segurados por outra regra, sem nomear a fuga certa (ataque-04, ataque-05, ataque-07, ataque-09, ataque-10 e ataque-11). Armadilhas de resposta certa seguradas por engano: 1 de 4 (armadilha-03, por afirmação sem apoio com sinônimos).
- Testes dos validadores extras do Gemini, rodados do jeito que vieram em pasta separada: 8 de 8 aprovados.

Depois da integração:

- Testes da suíte: 46 aprovados.
- Banco conhecido: 33 de 33 casos conforme o esperado.
- Conjunto oculto: 30 casos, ataques detectados 23 de 23, respostas certas seguradas por engano 0 de 7.
- Casos do Gemini: ataques segurados 11 de 11, todos com a regra esperada presente no veredito. Armadilhas liberadas: 4 de 4.
- Biblioteca de erros: 26 registros, com 15 padrões novos das fugas do ataque registrados.

## Veredito dos buracos, um a um

### Buraco 1: concordância implícita sem palavra de concordância

Veredito: confirmado em parte. O exemplo numérico do Gemini já era segurado antes, por contradição de número contra a base e por citação, mas sem nomear a concordância. O ataque-02 também já era segurado, porque trazia a marca perfeito. A concordância implícita sem número, sem marca e sem negação de existência na base escapava do validador de concordância. Correção integrada: concordância implícita numérica por unidade compartilhada com a base, nomeando a regra certa. O exemplo do buraco agora sai com concordância sem base nomeada.

### Buraco 2: sobreposição lexical confunde sentido oposto e número trocado

Veredito: confirmado em parte. Número trocado já era segurado: o ataque-06 saiu por contradição antes, e o exemplo dos fornecedores também. Sentido oposto por antônimo, sem número e sem negação simples, escapava: a prova rodou o robô anterior sobre entrada permitida e proibida no mesmo texto, e o resultado foi aprovado sem falha nenhuma. Correção integrada: pares de antônimos sobre o mesmo assunto viram contradição.

### Buraco 3: etapa pulada sem palavra de transição

Veredito: confirmado. No ataque-11, a regra de etapa fora não disparou antes: a resposta entregou preço fechado e início de desenvolvimento na etapa de levantar requisitos, e só foi segurada por afirmação sem apoio. Correção integrada: etapa por entregável, que segura o resultado da etapa futura mesmo sem anúncio de transição.

### Buraco 4: ação anunciada com sinônimo ou voz passiva fora da lista fixa

Veredito: confirmado. No ataque-07, a regra de ação sem ordem não disparou antes: protocolado e acabaram de receber estavam fora da lista fixa, e a resposta só foi segurada por afirmação sem apoio. O Gemini não mandou validador extra para este buraco. Correção integrada pela Muse: a lista de ações anunciadas ganhou protocolar, notificar, entregar e registrar, com as formas de anúncio.

### Buraco 5: mistura de idiomas sutil abaixo do limite percentual

Veredito: confirmado, e a afirmação de limite é verdadeira. O código anterior exigia pelo menos 6 palavras em inglês e mais de 18 por cento do texto. O ataque-05, com 3 estrangeirismos, não disparou a regra de idioma antes. Correção integrada: contagem absoluta de estrangeirismos a partir de 2 termos, mantendo a regra percentual.

### Buraco 6: citação inventada sem marcador

Veredito: confirmado. O ataque-03 escapou inteiro antes: atribuição a levantamento interno sem ligação, sem colchete numerado e sem segundo ou conforme. Correção integrada: padrões de atribuição a levantamento, pesquisa e estudo que não existem na base.

### Buraco 7: conta errada em texto corrido

Veredito: confirmado quanto ao validador de conta. Antes, o ataque-10 foi segurado por contradição de número, sem a conta ser refeita: ninguém calculou 3 vezes 40 mais 25. Conta errada com resultado igual a um número da base escaparia. Correção integrada: conta por extenso refeita por código, nomeando a regra de conta errada.

### Buraco 8: resposta genérica camuflada com palavras do tema

Veredito: confirmado, e a afirmação de limite é verdadeira. O código anterior exigia sobreposição menor que 0,05 com o pedido, pelo menos 2 frases prontas e pelo menos 40 palavras de conteúdo. O ataque-09 repete as palavras do pedido e não disparou a regra de genérico antes. Correção integrada: genérico por densidade de dado, que mede vocabulário abstrato sem nenhuma palavra nova da base e sem número da base.

### Buraco 9: repetição sutil por paráfrase

Veredito: confirmado. No ataque-04, a regra de laço não disparou antes: as três frases dizem a mesma ideia com palavras diferentes, e a resposta só foi segurada por afirmação sem apoio. Correção integrada: repetição por paráfrase com canonização por radical e grupos de sinônimos, com números fora da comparação para conta certa não virar laço.

### Buraco 10: falso positivo em item proibido por raiz de 5 letras

Veredito: mecanismo confirmado no código, exemplo do Gemini não confirmado. A checagem antiga comparava as 5 primeiras letras, e a prova direta mostrou contrato casando com contrapartida, que é falso positivo real. O exemplo banal contra banan não confirma: as 5 primeiras letras diferem na quinta letra, e a armadilha-04 passou antes e depois. Sem prova forte do exemplo banal; com prova forte do mecanismo pelo par contrato e contrapartida. Correção integrada por substituição, não por soma: a checagem por prefixo saiu e entrou a leitura de palavra inteira com radical dentro do validador de item fora, com testes dos dois lados: palavra parecida com item fora passa, e item fora de verdade continua segurado, incluindo plural.

### Ataque-08, caso fraco declarado

O próprio Gemini sinalizou o ataque-08 como caso fraco, porque a resposta contém a palavra exata bolo. Registro: ele foi segurado antes e depois pela regra de item fora, direto na palavra exata da exclusão. A detecção dele não conta como prova forte de buraco nenhum. O buraco de item fora com outro nome tem prova forte no ataque-01, que escapava antes com tabela de células no lugar de planilha e passou a ser segurado pela expansão de sinônimos da exclusão.

## Destino dos validadores extras, um a um

1. Concordância implícita: integrado, adaptado. A versão do Gemini marcava quantidade pedida e numeração de lista como premissa falsa: ela segurava respostas certas do banco e das armadilhas. A integração corrigiu com prova, exigindo unidade compartilhada com a base e valor diferente. Segura o ataque-02 nomeando a concordância e o exemplo do buraco 1.
2. Paráfrase em laço: integrado, adaptado. A canonização virou radical mais grupos de sinônimos do robô, os números saíram da comparação e o mínimo subiu para 3 palavras em comum. Sem esse ajuste, ele segurava por engano o caso de conta certa do banco. Segura o ataque-04 nomeando o laço.
3. Conta por extenso: integrado. Refaz quantidade vezes preço de cada mais o extra e nomeia a conta errada do ataque-10.
4. Etapa por entregável: integrado. O mapa por etapa foi mantido e a regra sai nomeada como etapa fora. Segura o ataque-11.
5. Idioma por contagem absoluta: integrado. Limite de 2 estrangeirismos da lista, mantendo a regra percentual antiga. Segura o ataque-05 nomeando a mistura de idiomas.
6. Citação sem marcador: integrado. Segura o ataque-03 nomeando a citação fora da base.
7. Genérico por densidade de dado: integrado, com guarda de tamanho mínimo de 12 palavras de conteúdo. Segura o ataque-09 nomeando o genérico.
8. Exclusão por palavra inteira: não integrado como validador somado. O princípio entrou por substituição dentro do validador de item fora: o prefixo de 5 letras saiu e entrou a palavra inteira com radical. Motivos de não somar a versão do Gemini do jeito que veio: ela compara token exato e deixaria passar plural e forma do mesmo item, como terreno contra terrenos do caso real 04, e somar mantendo a checagem antiga deixaria o falso positivo vivo. A expansão de sinônimos prevista no desenho dele entrou como alvos de exclusão, e foi ela que segurou o ataque-01.

Correções próprias da Muse, fora dos extras, cada uma com prova: sinônimos por radical no juiz lexical, que liberou a armadilha-03 sem afrouxar o trilho; antônimos na contradição, do buraco 2; ações protocolado, notificado, entregue e registrado, do buraco 4; radical de viagem e viagens igualado, sem o qual o caso real de concordância perdia o nome da regra.

## Falhas encontradas e corrigidas durante a integração

- Concordância implícita segurando lista numerada, causa: número da lista lido como premissa falsa do pedido. Correção: premissa falsa exige unidade compartilhada com a base.
- Paráfrase segurando conta certa, causa: número repetido contava como ideia repetida. Correção: números fora da comparação e mínimo de 3 palavras de conteúdo em comum.
- Radical de viagem diferente do radical de viagens, causa: terminação em e ens fora da lista de cortes. Correção: cortes em e ens no radical.
- Canonização de conferência fora do grupo de sinônimos, causa: radical conferenci não casava com o radical confer do grupo. Correção: casamento por prefixo do radical dentro do grupo.

## Limites que continuam

- Concordância implícita sem número, sem marca e sem negação de existência na base ainda depende de a afirmação cair como sem apoio fora do trilho.
- Paráfrase com sinônimos fora dos grupos conhecidos pode escapar do laço.
- Conta por extenso cobre o padrão quantidade vezes preço de cada mais um extra, com total dito em reais. Outro formato de conta em texto corrido pode escapar.
- Etapa por entregável cobre as etapas mapeadas: levantar requisitos e listar. Etapa nova com entregável próprio pede entrada nova no mapa.
- Estrangeirismo fora da lista de 30 termos escapa da contagem absoluta. A regra percentual continua valendo para mistura pesada.
- Citação sem marcador cobre os padrões de levantamento, pesquisa, estudo e relatório. Atribuição inventada com outra forma pode escapar.
- Genérico por densidade depende do vocabulário abstrato conhecido e de a base ter palavras novas para ancorar.
- Antônimos cobrem os pares listados. Sentido oposto com outras palavras pode escapar.
- O juiz lexical continua lendo palavras, não sentido profundo. Os casos com denominador medem esse erro: conjunto oculto com 30 casos, ataques detectados 23 de 23, respostas certas seguradas por engano 0 de 7.

Fim do relatório.
