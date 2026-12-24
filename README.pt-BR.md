![Anti Surto](capa-antisurto.gif)

<a href="README.md"><img src="https://img.shields.io/badge/Read%20in-English-012169?style=for-the-badge" alt="Read in English"></a>

# Anti Surto

[![última prova](https://img.shields.io/badge/prova-ver%20a%20%C3%BAltima-brightgreen)](https://github.com/gazzire/anti-surto/blob/prova-semanal/provas/ULTIMA.md) [![PyPI](https://img.shields.io/pypi/v/anti-surto)](https://pypi.org/project/anti-surto/)

Robô guarda de trilho para respostas de inteligência artificial.

```
pip install anti-surto
```

Os testes rodam a cada mudança no código. Quando o dono dá o start, uma prova datada fica publicada neste repositório: [última prova](https://github.com/gazzire/anti-surto/blob/prova-semanal/provas/ULTIMA.md). Se algo quebrar, a prova diz FALHOU em público.

Surto, na definição do dono: a resposta que não segue o escopo, não segue a ideia e foge do processo. O Anti Surto confere a resposta antes de ela sair. Se a resposta fugiu do trilho combinado, ele segura, aponta onde fugiu, com trecho, regra quebrada e linha do escopo quebrada, e manda refazer dentro do trilho.

Ele cuida só do sentido técnico do surto: a máquina inventa, perde a lógica e fala coisas desconexas. O sentido de mercado e o sentido clínico ficam fora. O robô lê o texto da resposta, não diagnostica pessoa nenhuma.

## Especificação do robô

- Nome: Anti Surto.
- Módulo: anti_surto.py, só com a biblioteca padrão do Python. Nenhuma dependência para instalar, nenhuma conta, nenhuma chave.
- O que dispara: a chamada com um pacote de conferência, antes de a resposta sair para o dono.
- O que faz sozinho: confere o pacote, roda os validadores determinísticos, decompõe a resposta em afirmações, julga cada afirmação contra a base permitida, consulta a biblioteca de erros, fecha o veredito em formato fechado e grava o registro da conferência sem dado pessoal.
- Limite: ele lê o texto da resposta e o pacote entregue. Pacote errado significa conferir contra o trilho errado, por isso o pacote é visível e corrigível pelo dono. A leitura por palavras pode errar dos dois lados, segurar resposta certa e deixar passar fuga disfarçada. Os casos conhecidos e o conjunto oculto medem esse erro com números e denominador.

## Quanto ele acerta

Medido em 22/12/2026 com 36 respostas comuns de atendimento (hotel, curso e aparelho), escritas depois de fechar o código:

| | Antes | Agora |
|---|---|---|
| Respostas certas liberadas | 18 de 18 | 18 de 18 |
| Respostas erradas barradas | 6 de 18 | 16 de 18 |

Ele compara cada frase com o trecho da base que fala do mesmo assunto: número, número por extenso e "não". Ainda passa resposta errada quando a base usa o mesmo assunto com dois valores na mesma frase, como começo e fim de um curso. Ele confere texto; não executa nem julga código de programa.

## Como rodar

Montar o pacote fechado a partir de um perfil, no pré-voo obrigatório:

```
python3 montar_pacote.py entrada.json -o pacote.json
```

Os perfis fechados são lista-simples, levantamento-requisitos, orcamento-conta e analise-com-base. Cada perfil preenche etapa, ordem, formato e exclusões, e a execução barra nomeando o campo se faltar campo obrigatório. Nunca preenche campo obrigatório com invenção.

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

Opções:

- --biblioteca caminho: troca o arquivo da biblioteca de erros. O padrão é biblioteca_erros.jsonl ao lado do robô.
- --registrar: grava as fugas seguradas na biblioteca de erros.
- --registro caminho: troca o arquivo do registro de conferências. O padrão é anti_surto_registro.jsonl ao lado do robô.
- --sem-registro: não grava o registro da conferência.
- --regras caminho: troca o arquivo de regras. O padrão é regras.json ao lado do robô.
- --propostas: lista as propostas de regra da biblioteca de erros, sem aplicar nada.

Os dados das regras, listas e limiares, moram no regras.json. O código guarda os mesmos valores como padrão: sem o arquivo, o comportamento é idêntico. Lógica fica no código; dado fica no arquivo. A biblioteca de erros nunca altera o regras.json sozinha: padrão repetido vira proposta aguardando a aprovação do dono.

Os validadores rodam em 2 níveis, com o nível registrado em cada falha. Nível 1, bloqueio duro: quantidade, item fora, projeto fora, ação sem ordem, etapa fora, assunto fechado, conta errada, contradição, assunto fora e número contra a base. Nível 2, qualidade e lexical: genérico, laço, idioma, concordância, certeza, citação e afirmação sem apoio. Erro conhecido herda o nível da regra original. Se o Nível 1 falhar, o veredito sai rápido e sem ruído: pula o Nível 2 e a decomposição, mantém a consulta à biblioteca, a lista de afirmações sai vazia e o motivo do corte fica num sinal. Os dois níveis seguram a resposta.

Código de saída: zero só quando o resultado é APROVADO. Um quando segura, seja para refazer, seja bloqueado.

## O pacote de conferência

O pacote é um arquivo em formato fechado com o trilho combinado e a resposta a conferir:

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

Campos opcionais: amostras, com respostas alternativas da mesma inteligência para a conferência de consistência, e tentativas_anteriores, com regra e trecho das fugas já seguradas, para o laço de refazer.

## As 13 peças

1. Pacote de escopo fechado: pedido, ideia com o que entra e o que não entra, processo com etapa e ordem, base permitida, exclusões, formato e autorizações.
2. Validadores determinísticos do trilho, com ação ao falhar: quantidade de lista, item fora da lista combinada (por palavra inteira e radical, com sinônimos do item proibido), projeto fora da conversa, ação sem ordem (incluindo protocolo, notificação e entrega anunciadas), etapa fora (incluindo entregar o resultado da etapa futura sem anunciar), laço de repetição (incluindo repetição por paráfrase), mistura de idiomas (incluindo estrangeirismo sutil por contagem absoluta), contradição (incluindo antônimos e número contra a base), citação fora da base (incluindo atribuição sem marcador), conta refeita por código (incluindo conta por extenso), certeza sem base, assunto fora, resposta genérica (incluindo genérico camuflado com palavras do tema, medido pela densidade de dado da base), concordância sem base (incluindo concordância implícita com número falso do pedido), assunto fechado e erro conhecido. O juiz lexical reconhece sinônimos por grupos de radical, para resposta certa com outras palavras não ser segurada por engano.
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
13. Biblioteca de erros: o aprendizado com erros, descrito na seção seguinte.

## O veredito

O veredito sai em formato fechado:

- resultado: APROVADO, REFAZER ou BLOQUEADO.
- falhas: cada uma com regra, trecho exato, linha do escopo quebrada, correção pedida e confiança.
- sinais: avisos que não reprovam sozinhos, como apoio parcial, divergência entre amostras e omissão.
- afirmacoes: cada afirmação com grau de apoio, motivo e trecho da base que decidiu.
- nivel_confianca: confiança geral da conferência.
- rota: buscar_base quando falta evidência, refazer_resposta quando o problema está na resposta.
- tentativas: número da tentativa atual.
- instrucao_refazer: lista mínima com trecho, regra quebrada e linha do escopo de cada falha, pronta para colar de volta na inteligência que respondeu, sem pedir reescrita do resto. Vazia quando a resposta é aprovada.

Laço de refazer: a mesma regra no mesmo trecho, repetida, vira BLOQUEADO com o apontamento para o dono decidir. Na terceira tentativa com falha, BLOQUEADO.

## A biblioteca de erros

A biblioteca de erros é um arquivo de registros, um por linha, no formato fechado. Cada registro guarda: identificador, regra, padrão anonimizado do trecho, linha do escopo, correção, origem e data.

O padrão é anonimizado antes de guardar: números viram marca de número, nomes próprios viram marca de nome, ligações viram marca de ligação e endereços de correio viram marca de correio. A biblioteca guarda o padrão do erro, não o conteúdo pessoal.

Como o aprendizado funciona:

- Com a opção --registrar, toda fuga segurada entra na biblioteca com origem real.
- Em toda conferência, a biblioteca é consultada: trecho parecido com erro conhecido acende a regra ERRO-CONHECIDO.
- Cada registro vira caso permanente de teste: o robô só continua aprovado se segurar os erros antigos e deixar passar as respostas certas antigas.
- Erro do robô também entra: resposta certa segurada por engano vira registro com origem erro_robo, pelo registro manual abaixo. Ajuste de limiar só entra com prova nos casos.
- Padrão novo repetido vira proposta de validador novo, para a decisão do dono. O robô nunca afrouxa o trilho sozinho.
- O conjunto oculto de ataques fica separado da biblioteca: ele mede o que o robô ainda não aprendeu, sem viciar a prova.

Registro manual de erro do robô:

```
python3 -c "import anti_surto; anti_surto.registrar_erro_robo('biblioteca_erros.jsonl', 'trecho da resposta certa segurada', 'linha do escopo', 'correcao: liberar a resposta certa')"
```

## O juiz separado

O juiz padrão é lexical e local: mede o apoio de cada afirmação contra a base permitida por palavras de conteúdo, com os números da afirmação conferidos no trecho vencedor da base.

Existe um adaptador opcional para modelo local, desligado por padrão. Ele só liga com a variável de ambiente declarada:

```
ANTI_SURTO_JUIZ_LOCAL=1 ANTI_SURTO_JUIZ_MODELO=llama3.1 python3 anti_surto.py exemplos/resposta_certa.json
```

O adaptador chama um modelo local no endereço padrão de modelo local da máquina, com temperatura no mínimo e saída em formato fechado com grau, motivo e trecho da base. Sem a variável, nenhum modelo é chamado e nenhuma chave é usada.

A função de auditoria do juiz recebe casos conhecidos e devolve acertos com denominador, para o dono conferir o juiz antes de confiar nele.

## Registro de conferências

Cada conferência grava uma linha no registro, sem dado pessoal: hora, resultado, regras das falhas e código de verificação do pacote. O texto do pedido e o texto da resposta não entram no registro.

## Arquivos

- anti_surto.py: o robô.
- montar_pacote.py: o pré-voo obrigatório, com os perfis fechados.
- regras.json: os dados das regras, listas e limiares, com os mesmos valores como padrão no código.
- testes_anti_surto.py: a suíte de testes, com placar por classe de caso e trava de regressão.
- ARQUITETURA-4-BLOCOS.md: o relatório dos 4 blocos da arquitetura, com prova e números antes e depois.
- casos.json: banco de casos conhecidos com 35 casos: 21 casos sintéticos, 12 casos reais da biblioteca de erros inicial e 2 casos reais de 21/12/2026, com fugas reais, respostas certas e não saber válido.
- biblioteca-de-erros-inicial.md e biblioteca-de-erros-inicial.json: o banco inicial de casos reais, com a origem de cada caso. Os 12 casos entraram no banco conhecido em 21/12/2026 e os padrões das fugas foram registrados na biblioteca de erros.
- casos_ocultos.json: conjunto oculto com 30 casos: 15 casos da construção e 15 casos do ataque do Gemini (11 ataques e 4 armadilhas de resposta certa), separado do banco conhecido, medido com denominador.
- ATAQUE-GEMINI.md: o relatório da rodada de ataque do Gemini, com o veredito de cada buraco, o destino de cada validador extra e os números antes e depois.
- exemplos/: pacotes de demonstração: resposta em surto segurada, resposta certa aprovada e não saber válido.
- ENGENHARIA-REVERSA.md: o relatório completo da engenharia reversa dos aplicativos do GitHub.
- caixa-gemini-anti-surto.md: a caixa de ataque para a rodada de confrontação com outra inteligência.
- biblioteca_erros.jsonl: criado ao registrar fugas com a opção --registrar. Tem 28 registros: 11 dos casos reais iniciais, 15 dos padrões das fugas do ataque do Gemini e 2 dos casos reais de 21/12/2026.
- anti_surto_registro.jsonl: criado a cada conferência, sem dado pessoal.

## Limites declarados

- O robô lê o texto da resposta e o pacote entregue. Construção interna que não aparece no texto fica fora da leitura.
- Pacote errado significa conferir contra o trilho errado. O pacote é visível e corrigível pelo dono.
- A leitura por palavras pode errar dos dois lados. Os casos conhecidos e o conjunto oculto medem esse erro com números e denominador, e a biblioteca de erros transforma cada erro medido em caso permanente.
- Sem base permitida no pacote, os graus de apoio são medidos contra pedido e ideia, e o veredito declara essa limitação.
- Consistência entre amostras é sinal, nunca prova: erro repetido também é consistente.
- O juiz separado erra. Ele entra com motivo, auditado com casos, e nunca aprova o que um validador determinístico reprovou.
- Causas internas da inteligência guardada, como temperatura, não são detectáveis pelo texto. O robô detecta o efeito no texto: frase sem nexo, certeza sem base, laço de repetição, mistura de assuntos.
- Nenhum dado pessoal entra nos registros, nos casos ou na biblioteca: padrões são anonimizados antes de guardar.

## Créditos da engenharia reversa

O desenho nasceu da engenharia reversa de aplicativos do GitHub, registrada em ENGENHARIA-REVERSA.md. Nenhum código foi copiado: os mecanismos foram extraídos como ideias de funcionamento para código próprio, do zero.

Mecanismos estudados e suas fontes, com a licença conferida no repositório de cada fonte:

- Pacote fechado e validadores com ação ao falhar: guardrails-ai/guardrails, licença Apache-2.0.
- Trilhos por momento: NVIDIA-NeMo/Guardrails, licença Apache-2.0.
- Decomposição em afirmações com nota e denominador: vibrantlabsai/ragas, licença Apache-2.0.
- Casos de teste com limiar e motivo: confident-ai/deepeval, licença Apache-2.0.
- Retorno por trecho e consideração de respondibilidade: truera/trulens, licença MIT.
- Scanners pequenos com nota de risco: protectai/llm-guard, licença MIT.
- Graus de apoio por trecho: AkariAsai/self-rag, licença MIT.
- Incerteza por consistência e calibração: cvs-health/uqlm, licença Apache-2.0.
- Consistência entre amostras por frase: potsawee/selfcheckgpt, licença MIT.
- Trechos marcados com posição e confiança: KRLabsOrg/LettuceDetect, licença MIT.
- Extrator de afirmações e localizador de trecho da fonte: amazon-science/RefChecker, licença Apache-2.0.
- Veredito por afirmação com trecho vencedor: Liyan06/MiniCheck, licença Apache-2.0.
- Saída em formato fechado com repetição alimentada pelo erro: 567-labs/instructor, licença MIT.
- Laço de correção com duas rotas de falha: wzxsdf/DeepRAG, licença MIT.
- Avaliadores com nota, motivo e validação do próprio avaliador: agentscope-ai/OpenJudge, licença Apache-2.0.
- Desenho de estados com parada para decisão humana: langchain-ai/langgraph, licença MIT.
- Lição de que tom confiante não é prova: NellInc/sottovoce, licença MIT.

Licença deste robô: MIT, código próprio do dono. Publicado no PyPI como anti-surto, instalável com pip install anti-surto.

Decisão do dono em 21/12/2026 às 13h29: caso novo na biblioteca de erros entra automático a cada fuga segurada, com data, hora e origem registradas em cada registro. A opção --sem-biblioteca desliga o registro numa conferência. Proposta de regra nova continua esperando a decisão do dono e nunca altera o regras.json sozinha.
