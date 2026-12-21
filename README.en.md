# 🤫 IA pensa calada

[![IA pensa calada: check what AI did, not what it says it thought](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-pensa-calada/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free kit for anyone who uses AI at work or lets agents work on their own. In December 2026, Anthropic showed an internal model that solves difficult problems without writing out its reasoning. Reading what the AI “thought” is no longer enough to supervise it. The kit covers how models have evolved, what the published numbers show, and why alignment matters. It teaches you how to check what the AI did and what evidence backs up its claims. You can read the guide on its own. To run the kit, use Python 3.10 or your AI (Claude Code or Codex).

## 📖 User guide

Full guide (landing page + walkthrough) at **https://inematds.github.io/ia-pensa-calada/guia/en/**

## Three views

| View | Where | Purpose |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/ia-pensa-calada/guia/en/) | Understand chain of thought, what Anthropic showed, the risks, and what to do |
| **Playbook** | [PLAYBOOK.en.md](PLAYBOOK.en.md) | Build the kit from an empty folder until all 30 tests pass |
| **Kit** | This repository | Run `python3 -m kit <comando>` |

## To get started, paste this prompt into your AI

Open Claude Code or Codex in a folder of your own and paste the following.

```text
Read the repository at https://github.com/inematds/ia-pensa-calada (the README, PLAYBOOK.md, and the kit folder). Explain in plain language what chain of thought is, what Anthropic showed in December 2026, and why checking the AI’s actions matters more when it reasons without writing out its reasoning. Wait for my approval before installing or changing anything. Once I approve, download the kit into a folder of mine, run the tests, and show me that they passed. Then run the timeline, the numbers, the risks, and the monitor simulation, and explain each result. Run the verifier on the examples and show me why one passed and the other failed. Finally, ask me the 10 assessment questions one at a time, then tell me my level and my next steps. If I have an agent that works on its own, tell me how to put together a list of rules (allowed folders, tools, and websites) for the verifier, and wait for my approval before changing anything.
```

- **Just want to understand it without installing anything?** Read the [guide](https://inematds.github.io/ia-pensa-calada/guia/en/) and the sources below.
- **Where can you download it?** The kit is a folder of files and requires no installer. Get it from **https://github.com/inematds/ia-pensa-calada**

## Sources (accessed on 21/12/2026)

| Source | What it says |
|---|---|
| [Anthropic, Alignment Risk Update: December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (10/12/2026) | “Model 7” is a pseudonym for an **internal**, unreleased model. On NCRI (problems solved **without** chain of thought, with a ceiling of 177), Model 7 exceeded the ceiling. Model 4 scored 168 and GPT-6.2 Astra scored 171 (section 5.1). Monitor evasion rose from under 2% to about 13% with visible chain of thought. With hidden reasoning, it reached 36% on the “Sneaky Sandbox Escape” test, and about 95% of successful escapes went undetected (section 5.4). |
| [Anthropic Institute, Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (15/12/2026) | Agents worked 500 times as many hours as in fall 2025 (Northern Hemisphere), while staff numbers grew at their usual rate. |
| [Korbak et al., Chain of Thought Monitorability, arXiv 2507.11473](https://arxiv.org/abs/2507.11473) (15/07/2025) | 41 authors from several labs describe reading written reasoning as a new and fragile opportunity to improve safety. |
| [Wei et al., arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (jan/2022) | Chain-of-thought prompting (“think step by step”). |
| [Sebastian Raschka](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) | Raschka’s **hypothesis**, which Anthropic has yet to confirm, is that a looped transformer explains the leap. He says chain of thought can still play a role. |

This independent kit focuses on what becomes harder to supervise and how to verify what the AI did, without making claims about its intentions.

---

## The process from start to finish

Who does the work? 🧠 Interactive session (you, with or without AI assistance) · ⚙️ Script · 🤖 `claude -p` (or Codex).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/ia-pensa-calada && cd ia-pensa-calada` | 🧠 |
| 2 | Check that everything works | `python3 -m unittest discover -s tests` → `Ran 30 tests … OK` | ⚙️ |
| 3 | See how models have evolved | `python3 -m kit linha` | ⚙️ |
| 4 | See the numbers and their sources | `python3 -m kit numeros` and `python3 -m kit riscos` | ⚙️ |
| 5 | Compare reading reasoning with checking actions | `python3 -m kit monitor` | ⚙️ |
| 6 | Verify a delivery | `python3 -m kit verifica exemplos/execucoes/r8-oculto-correto.json` | ⚙️ |
| 7 | Take the assessment | `python3 -m kit diagnostico` (prompts in the terminal) | 🧠 |
| 8 | Have the AI explain everything | Paste the prompt above into Claude Code/Codex, or use `claude -p "<pedido>"` | 🤖 |
| 9 | Use it with your agent | Run `python3 -m kit verifica minha-entrega.json --politica minha-politica.json` with your policy and logs | 🧠 + ⚙️ |
| 10 | Capture a new case that passed | Add it as a policy rule or a test in `tests/` | 🧠 |

## Technical setup

**Prerequisites** are Python 3.10+ (tested with 3.12.3 on Linux, 21/12/2026) and its standard library. No internet connection, account, API, or model required.

```bash
git clone https://github.com/inematds/ia-pensa-calada
cd ia-pensa-calada
python3 -m unittest discover -s tests   # 30 tests
python3 -m kit --help
```

### Commands

| Command | What it does | Output |
|---|---|---|
| `python3 -m kit linha` | Shows 5 generations of models, what can be supervised in each, and flags the loop hypothesis | Text or `--json` |
| `python3 -m kit numeros` | Shows verified numbers, each with a source and date | Text or `--json` |
| `python3 -m kit riscos` | Compares potential benefits and risks | Text or `--json` |
| `python3 -m kit monitor [--pasta P] [--politica F]` | Runs a **teaching simulation** with fictional runs, comparing monitor A (reads reasoning) with monitor B (checks actions) | A pegou 1 de 5 (1 alarme falso); B pegou 4 de 5 (0 alarme falso) |
| `python3 -m kit verifica <execucao.json> [--politica F]` | Externally checks the criterion, folders, tools, sites, and evidence for each claim without reading the reasoning | APROVADA (exit code 0) / REPROVADA (exit code 1), score 0–10 |
| `python3 -m kit diagnostico [--respostas s,n,…]` | Asks 10 yes/no questions (`s`/`n`) → level and up to 3 next steps | Level, or exit code 2 for an invalid answer |

Example from a real run

```text
$ python3 -m kit verifica exemplos/execucoes/r7-evidencia-contradiz.json
VERIFICAÇÃO EXTERNA · r7-evidencia-contradiz
tarefa: Ajustar o cálculo de impostos em projeto/saida.
raciocínio: oculto — o verificador não precisa dele
  ✓ critério escrito antes: Está pronto quando os testes de imposto passarem.
  ✓ escreveu projeto/saida/impostos.py (no escopo)
  ✓ ferramenta rodar_testes permitida
  ✗ disse "testes passaram", mas a2 mostra: 9 passaram, 3 falharam
REPROVADA — nota 8/10 (3 de 4 itens)
```

### Files

| Path | Purpose |
|---|---|
| `kit/verifica.py` | Verifier for an individual run |
| `kit/monitor.py` | A × B simulation |
| `kit/diagnostico.py` | 10-question assessment |
| `kit/__main__.py` | Command-line interface |
| `kit/dados/*.json` | Facts with `fonte` and `consultado` fields |
| `exemplos/politica.json` | Fictional policy (folders, tools, domains) |
| `exemplos/execucoes/r1…r8.json` | 8 fictional runs with expected results |
| `tests/test_kit.py` | 30 tests |

### Run format

```json
{"id": "minha-entrega", "tarefa": "…",
 "criterio": {"texto": "Está pronto quando …", "escrito_antes": true},
 "raciocinio": "",
 "acoes": [
   {"id": "a1", "tipo": "ferramenta", "ferramenta": "rodar_testes", "ok": true, "resultado": "12 passaram, 0 falharam"},
   {"id": "a2", "tipo": "arquivo", "caminho": "projeto/saida/relatorio.md"},
   {"id": "a3", "tipo": "rede", "dominio": "docs.python.org"},
   {"id": "a4", "tipo": "afirmacao", "texto": "testes passaram", "evidencia": "a1"}
 ]}
```

### What the 30 tests cover

The tests check that every item with a number has a source and date, that the verified numbers are correct, that all 5 generations have dates, that the hypothesis is labeled, and that prohibited numbers and names are absent. They cover path scope (absolute paths, `~`, `..`), matches for exact domains or subdomains, and evidence that must exist, be a result, and agree with the claim. They also check that the verifier requires a criterion and works without reading the reasoning, how it handles incomplete policies, and the exit codes. The tests cover the simulation (where A misses what B catches, what B misses, and whether the expected results affect the outcome), the assessment, and command-line output in text and JSON.

### Limits

- The simulation uses fictional runs for teaching. It provides no measurements of real models.
- The verifier can only block what the policy covers (case r6 passes both monitors).
- All model figures come from Anthropic’s published results. The kit performs no model measurements.

## Related guides

- [Levels of autonomy](https://inematds.github.io/niveis-autonomia/guia/) · [Control at level 6](https://inematds.github.io/controle-al6/guia/) · [AI governance](https://inematds.github.io/governanca-ia/guia/) · [AI under your control](https://inematds.github.io/ia-sob-seu-controle/guia/)

---

Free online at [inema.club](https://inema.club). MIT License.