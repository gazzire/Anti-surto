![Anti Surto](capa-antisurto.gif)

<a href="README.pt-BR.md"><img src="https://img.shields.io/badge/Ler%20em-Portugu%C3%AAs-009c3b?style=for-the-badge" alt="Ler em Português"></a>

# Anti Surto (Anti Hallucination)

[![latest proof](https://img.shields.io/badge/proof-see%20the%20latest-brightgreen)](https://github.com/gazzire/anti-surto/blob/prova-semanal/provas/ULTIMA.md) [![PyPI](https://img.shields.io/pypi/v/anti-surto)](https://pypi.org/project/anti-surto/)

Guardrail bot for artificial intelligence answers. It reads answers written in Portuguese.

```
pip install anti-surto
```

The tests run on every code change. When the owner presses start, a dated proof is published in this repository: [latest proof](https://github.com/gazzire/anti-surto/blob/prova-semanal/provas/ULTIMA.md). If something breaks, the proof says FALHOU (failed) in public.

"Surto", as the owner defines it: an answer that does not follow the scope, does not follow the idea and strays from the process. Anti Surto checks the answer before it goes out. If the answer left the agreed track, it holds it, points to where it strayed, with the passage, the broken rule and the broken line of the scope, and asks for it to be redone on track.

It covers only the technical sense of the term: the machine makes things up, loses logic and says disconnected things. The market sense and the clinical sense are out. The bot reads the text of the answer; it does not diagnose anyone.

## Bot specification

- Name: Anti Surto.
- Module: anti_surto.py, Python standard library only. No dependency to install, no account, no key.
- What triggers it: a call with a check package, before the answer goes out to the owner.
- What it does on its own: checks the package, runs the deterministic validators, breaks the answer into claims, judges each claim against the allowed base, consults the error library, closes the verdict in a fixed format and writes the check record with no personal data.
- Limit: it reads the answer's text and the package delivered. A wrong package means checking against the wrong track, so the package is visible and can be corrected by the owner. Reading by words can err both ways, holding a right answer and letting a disguised escape through. The known cases and the hidden set measure this error with numbers and a denominator.

## How accurate it is

Measured on December 22, 2026 with 36 ordinary customer service answers (hotel, course and device), written after the code was closed:

| | Before | Now |
|---|---|---|
| Right answers released | 18 of 18 | 18 of 18 |
| Wrong answers blocked | 6 of 18 | 16 of 18 |

It compares each sentence with the passage of the base on the same subject: number, number written in words and "não" (not). A wrong answer still passes when the base uses the same subject with two values in the same sentence, such as the start and end of a course. It checks text; it does not run or judge program code.

## How to run

Build the closed package from a profile, in the mandatory pre-flight:

```
python3 montar_pacote.py entrada.json -o pacote.json
```

The closed profiles are lista-simples, levantamento-requisitos, orcamento-conta and analise-com-base. Each profile fills in step, order, format and exclusions, and the run stops, naming the field, if a required field is missing. It never fills a required field with invention.

Check an answer:

```
python3 anti_surto.py exemplos/resposta_certa.json
```

Check and record the held escapes in the error library:

```
python3 anti_surto.py exemplos/resposta_em_surto.json --registrar
```

Run the tests:

```
python3 testes_anti_surto.py
```

Options:

- --biblioteca path: changes the error library file. The default is biblioteca_erros.jsonl next to the bot.
- --registrar: saves held escapes in the error library.
- --registro path: changes the check log file. The default is anti_surto_registro.jsonl next to the bot.
- --sem-registro: does not write the check record.
- --regras path: changes the rules file. The default is regras.json next to the bot.
- --propostas: lists the rule proposals from the error library, without applying anything.

The rule data, lists and thresholds, live in regras.json. The code keeps the same values as defaults: without the file, behavior is identical. Logic stays in the code; data stays in the file. The error library never changes regras.json by itself: a repeated pattern becomes a proposal waiting for the owner's approval.

The validators run at 2 levels, with the level recorded in each failure. Level 1, hard block: quantity, outside item, outside project, action without an order, outside step, closed subject, wrong sum, contradiction, outside subject and number against the base. Level 2, quality and lexical: generic, loop, language, agreement, certainty, quotation and unsupported claim. A known error inherits the level of the original rule. If Level 1 fails, the verdict comes out fast and without noise: it skips Level 2 and the breakdown, keeps the library lookup, the list of claims comes out empty and the reason for the cut goes into a signal. Both levels hold the answer.

Exit code: zero only when the result is APROVADO (approved). One when it holds, whether to redo or blocked.

## The check package

The package is a file in a closed format with the agreed track and the answer to check:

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

Optional fields: amostras, with alternative answers from the same AI for the consistency check, and tentativas_anteriores, with rule and passage of escapes already held, for the redo loop.

## The 13 parts

1. Closed scope package: request, idea with what is in and what is out, process with step and order, allowed base, exclusions, format and authorizations.
2. Deterministic track validators, with an action on failure: list quantity, item outside the agreed list (by whole word and stem, with synonyms of the forbidden item), project outside the conversation, action without an order (including announced protocol, notification and delivery), outside step (including delivering the result of a future step without announcing it), repetition loop (including repetition by paraphrase), language mixing (including subtle foreign words by absolute count), contradiction (including antonyms and number against the base), quotation outside the base (including unmarked attribution), sum redone by code (including sums written in words), certainty without a base, outside subject, generic answer (including generic text camouflaged with topic words, measured by the density of data from the base), agreement without a base (including implicit agreement with a false number from the request), closed subject and known error. The lexical judge recognizes synonyms by stem groups, so a right answer in other words is not held by mistake.
3. Breakdown into claims, with a degree of support per claim: total, partial or unsupported, always with the passage of the base that decided.
4. Exact pointing: passage that strayed, broken rule, broken scope line and confidence level.
5. Separate judge, with a mandatory reason and closed format, audited with known cases. Whoever wrote does not judge themselves, and the judge never approves what a deterministic validator failed.
6. Consistency between samples as a signal, never as proof.
7. Correction loop with two failure routes: missing evidence goes back to look for a base, a problem in the answer goes back to generate with the pointing.
8. Tracks by moment, in plain Python: the entry checks the package, the exit checks the answer, and the stop for the owner's decision sits in the middle.
9. Verdict in a closed format, always the same, feeding the redo with the exact error.
10. Not knowing as a valid answer, when the base does not support one. If the base supports it and the answer says it does not know, the bot records an omission signal, without failing it.
11. Agreement without a base as its own escape: agreeing with a claim the base contradicts or does not support holds the answer. Disagreeing with a base passes.
12. Permanent proof: real escape cases become tests, the hidden set of attacks measures what escapes, and every number comes with the total beside it.
13. Error library: learning from errors, described in the next section.

## The verdict

The verdict comes out in a closed format:

- resultado: APROVADO, REFAZER (redo) or BLOQUEADO (blocked).
- falhas: each with rule, exact passage, broken scope line, requested correction and confidence.
- sinais: warnings that do not fail on their own, such as partial support, divergence between samples and omission.
- afirmacoes: each claim with degree of support, reason and the passage of the base that decided.
- nivel_confianca: overall confidence of the check.
- rota: buscar_base when evidence is missing, refazer_resposta when the problem is in the answer.
- tentativas: current attempt number.
- instrucao_refazer: minimal list with passage, broken rule and scope line of each failure, ready to paste back into the AI that answered, without asking it to rewrite the rest. Empty when the answer is approved.

Redo loop: the same rule on the same passage, repeated, becomes BLOQUEADO with the pointing for the owner to decide. On the third failed attempt, BLOQUEADO.

## The error library

The error library is a file of records, one per line, in a closed format. Each record keeps: identifier, rule, anonymized pattern of the passage, scope line, correction, origin and date.

The pattern is anonymized before saving: numbers become a number mark, proper names become a name mark, phone numbers become a phone mark and email addresses become an email mark. The library keeps the pattern of the error, not the personal content.

How learning works:

- With the --registrar option, every held escape goes into the library with real origin.
- On every check, the library is consulted: a passage similar to a known error lights the ERRO-CONHECIDO (known error) rule.
- Each record becomes a permanent test case: the bot only stays approved if it holds the old errors and lets the old right answers pass.
- The bot's own errors also go in: a right answer held by mistake becomes a record with origin erro_robo, through the manual record below. A threshold adjustment only goes in with proof on the cases.
- A repeated new pattern becomes a proposal for a new validator, for the owner to decide. The bot never loosens the track on its own.
- The hidden set of attacks stays separate from the library: it measures what the bot has not learned yet, without biasing the proof.

Manual record of a bot error:

```
python3 -c "import anti_surto; anti_surto.registrar_erro_robo('biblioteca_erros.jsonl', 'trecho da resposta certa segurada', 'linha do escopo', 'correcao: liberar a resposta certa')"
```

## The separate judge

The default judge is lexical and local: it measures the support of each claim against the allowed base by content words, with the claim's numbers checked in the winning passage of the base.

There is an optional adapter for a local model, off by default. It only turns on with the declared environment variable:

```
ANTI_SURTO_JUIZ_LOCAL=1 ANTI_SURTO_JUIZ_MODELO=llama3.1 python3 anti_surto.py exemplos/resposta_certa.json
```

The adapter calls a local model at the machine's default local model address, with minimum temperature and output in a closed format with degree, reason and passage of the base. Without the variable, no model is called and no key is used.

The judge audit function takes known cases and returns hits with a denominator, so the owner can check the judge before trusting it.

## Check log

Each check writes one line to the log, with no personal data: time, result, rules of the failures and verification code of the package. The request text and the answer text do not go into the log.

## Files

- anti_surto.py: the bot.
- montar_pacote.py: the mandatory pre-flight, with the closed profiles.
- regras.json: the rule data, lists and thresholds, with the same values as defaults in the code.
- testes_anti_surto.py: the test suite, with a score per case class and a regression lock.
- ARQUITETURA-4-BLOCOS.md: the report on the 4 architecture blocks, with proof and numbers before and after.
- casos.json: bank of known cases with 35 cases: 21 synthetic cases, 12 real cases from the initial error library and 2 real cases from December 21, 2026, with real escapes, right answers and valid "I don't know".
- biblioteca-de-erros-inicial.md and biblioteca-de-erros-inicial.json: the initial bank of real cases, with the origin of each case. The 12 cases entered the known bank on December 21, 2026 and the escape patterns were recorded in the error library.
- casos_ocultos.json: hidden set with 30 cases: 15 cases from the build and 15 cases from Gemini's attack (11 attacks and 4 right answer traps), separate from the known bank, measured with a denominator.
- ATAQUE-GEMINI.md: the report of Gemini's attack round, with the verdict on each hole, the fate of each extra validator and the numbers before and after.
- exemplos/: demonstration packages: a held surto answer, an approved right answer and a valid "I don't know".
- ENGENHARIA-REVERSA.md: the full report of the reverse engineering of GitHub applications.
- caixa-gemini-anti-surto.md: the attack box for the confrontation round with another AI.
- biblioteca_erros.jsonl: created when escapes are recorded with the --registrar option. It has 28 records: 11 from the initial real cases, 15 from the escape patterns of Gemini's attack and 2 from the real cases of December 21, 2026.
- anti_surto_registro.jsonl: created at each check, with no personal data.

The documents listed above are written in Portuguese.

## Stated limits

- The bot reads the answer's text and the delivered package. Internal construction that does not show in the text is outside the reading.
- A wrong package means checking against the wrong track. The package is visible and can be corrected by the owner.
- Reading by words can err both ways. The known cases and the hidden set measure this error with numbers and a denominator, and the error library turns each measured error into a permanent case.
- Without an allowed base in the package, degrees of support are measured against request and idea, and the verdict states this limitation.
- Consistency between samples is a signal, never proof: a repeated error is also consistent.
- The separate judge makes mistakes. It comes with a reason, is audited with cases, and never approves what a deterministic validator failed.
- Internal causes of the guarded AI, such as temperature, cannot be detected from the text. The bot detects the effect in the text: nonsense sentence, certainty without a base, repetition loop, mixing of subjects.
- No personal data goes into the logs, cases or library: patterns are anonymized before saving.

## Reverse engineering credits

The design came from reverse engineering applications on GitHub, recorded in ENGENHARIA-REVERSA.md. No code was copied: the mechanisms were extracted as working ideas for original code, written from scratch.

Mechanisms studied and their sources, with the license checked in each source repository:

- Closed package and validators with an action on failure: guardrails-ai/guardrails, Apache-2.0 license.
- Tracks by moment: NVIDIA-NeMo/Guardrails, Apache-2.0 license.
- Breakdown into claims with score and denominator: vibrantlabsai/ragas, Apache-2.0 license.
- Test cases with threshold and reason: confident-ai/deepeval, Apache-2.0 license.
- Feedback per passage and answerability consideration: truera/trulens, MIT license.
- Small scanners with risk score: protectai/llm-guard, MIT license.
- Degrees of support per passage: AkariAsai/self-rag, MIT license.
- Uncertainty by consistency and calibration: cvs-health/uqlm, Apache-2.0 license.
- Consistency between samples per sentence: potsawee/selfcheckgpt, MIT license.
- Marked passages with position and confidence: KRLabsOrg/LettuceDetect, MIT license.
- Claim extractor and source passage locator: amazon-science/RefChecker, Apache-2.0 license.
- Verdict per claim with winning passage: Liyan06/MiniCheck, Apache-2.0 license.
- Closed format output with retry fed by the error: 567-labs/instructor, MIT license.
- Correction loop with two failure routes: wzxsdf/DeepRAG, MIT license.
- Evaluators with score, reason and validation of the evaluator itself: agentscope-ai/OpenJudge, Apache-2.0 license.
- State design with a stop for human decision: langchain-ai/langgraph, MIT license.
- The lesson that a confident tone is not proof: NellInc/sottovoce, MIT license.

License of this bot: MIT, the owner's own code. Published on PyPI as anti-surto, installable with pip install anti-surto.

Owner's decision on December 21, 2026 at 1:29 p.m.: a new case goes into the error library automatically at each held escape, with date, time and origin recorded in each record. The --sem-biblioteca option turns off the recording for one check. A new rule proposal still waits for the owner's decision and never changes regras.json by itself.
