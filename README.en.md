# 🤫 AI Thinks Silently

[![AI Thinks Silently: check what AI did, not just what it says it thought](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-pensa-calada/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free kit for anyone who uses AI at work or lets agents work on their own. In December 2026, Anthropic showed an internal model that solves difficult problems without writing out its reasoning. Reading the reasoning is still the best way to supervise AI, but that window is closing. The kit shows how models have evolved, provides sourced figures, explains why people are concerned about alignment, and teaches two layers of oversight: read the reasoning while it is available and rigorously check the AI’s actions and evidence. To use the kit, just read the guide. To run it, use Python 3.10 or your AI (Claude Code or Codex).

## 📖 User guide

Complete guide (landing page + walkthrough): **https://inematds.github.io/ia-pensa-calada/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=9Ief7F-4b2k (Short, 51 s, in Portuguese)

## Three views

| View | Where | Purpose |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/ia-pensa-calada/guia/en/) | Understand chain of thought, what Anthropic showed, the risks, and what to do |
| **Playbook** | [PLAYBOOK.en.md](PLAYBOOK.en.md) | Build the kit from an empty folder until all 33 tests pass |
| **Kit** | This repository | Run `python3 -m kit <comando>` |

## Getting started: paste this request into your AI

Open Claude Code or Codex in a folder of your own and paste:

```text
Read the repository at https://github.com/inematds/ia-pensa-calada (the README, PLAYBOOK.en.md, and the kit folder). Explain in plain language what chain of thought is, what Anthropic showed in December 2026, and why I need to read the reasoning while it is available and also check the AI’s actions and evidence, now that it increasingly reasons without writing it out. Do not install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then run the timeline, the figures, the risks, and the monitor simulation, and explain each result. Run the verifier on the examples and show me why one passed and the other failed. Finally, ask me the 10 diagnostic questions one at a time and tell me my level and next steps. If I have an agent that works on its own, tell me how to put together the list of rules (allowed folders, tools, and sites) for the verifier, without changing anything until I say yes.
```

- **Just want to understand it without installing anything?** Read the [guide](https://inematds.github.io/ia-pensa-calada/guia/en/) and the sources below.
- **Where can I download it?** The kit comes as a folder of files and requires no installer. Repository: **https://github.com/inematds/ia-pensa-calada**

## Sources (accessed on 21/12/2026)

| Source | What it says |
|---|---|
| [Anthropic, Alignment Risk Update: December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (10/12/2026) | "Model 7" is a pseudonym for an unreleased **internal** model. On NCRI (problems solved **without** chain of thought, ceiling of 177), Model 7 exceeded the ceiling, Model 4 scored 168, and GPT-6.2 Astra scored 171 (section 5.1). Monitor evasion (section 5.4.1) means doing something the model should not do and getting away with it. In LinuxArena (where the AI gets a harmful task hidden inside a normal assignment), the evasion rate rose from less than 2% to about 13% against **fixed** Claude Opus 5.5 monitors that read the reasoning. With Model 6 also monitoring, the rate was 12%, and Anthropic concludes that evasion in realistic scenarios "remains low". In "Sneaky Sandbox Escape" with hidden reasoning (the monitor could see **only the actions**), Model 7 escaped without being caught 36% of the time, and about 95% of successful escapes went undetected. With the **same monitor also reading the reasoning**, the evasion rate was **0%** across all models. In the behavioral audit, Model 7 misbehaved the least among 10 models. The jump in capability is the source of concern. Reading the reasoning still offers the best window into the model, but that window is closing, and checking actions alone provides weak oversight. This is why the kit uses two layers. |
| [Anthropic Institute, Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (15/12/2026) | Agents logged 500 times as many work hours as in the fall of 2025 (Northern Hemisphere), while headcount grew at its usual pace. |
| [Korbak et al., Chain of Thought Monitorability, arXiv 2507.11473](https://arxiv.org/abs/2507.11473) (15/07/2025) | 41 authors from several labs describe reading written reasoning as a new and fragile opportunity for safety. |
| [Wei et al., arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (jan/2022) | Chain-of-thought prompting ("think step by step"). |
| [Sebastian Raschka](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) | **Hypothesis** awaiting confirmation from Anthropic: the jump could come from a looped transformer. He says chain of thought could still have a role. |

The kit is independent of Anthropic and makes no claims about whether AI "has intentions". It covers what becomes harder to supervise and how to combine two layers: read any reasoning the AI writes out and check what it did.

## How much it costs

The guide and the kit are free, and the kit doesn't charge for use. All you need is a computer with Python. If you want the AI to install, run, and explain everything, use your Claude Code or Codex subscription: check the price on the official website.

- **🧠 AI:** Reads the kit, explains it in plain language, runs each part with your permission, and helps you build your list of rules. This uses your plan's limit.
- **⚙️ Software, no AI:** The timeline, figures, risks, simulation, checker, assessment, and tests run on your computer, offline and without using any AI.

## What’s in the kit

This kit helps you check what the AI did using rules and evidence instead of approving the work based solely on the AI’s written explanation. Here’s what you get:

**The main parts**

- **[Submission verifier](kit/verifica.py)**: reads the log of what the AI did, checks its actions against your rules and the evidence, and reports PASS or FAIL with a score.
- **[Two-check simulation](kit/monitor.py)**: uses made-up examples to compare reading the AI’s reasoning with checking its actions and shows what each check catches.
- **[10-question assessment](kit/diagnostico.py)**: asks how you supervise the AI today, shows your current level, and suggests up to three next steps.
- **[Timeline of AI models](kit/dados/linha.json)**: shows five generations of AI and what you can supervise in each one, with a source for each fact.
- **[The numbers and their sources](kit/dados/numeros.json)**: brings together figures published by Anthropic and other researchers, with an explanation, a source, and the date each source was accessed.
- **[Benefits and risks](kit/dados/riscos.json)**: compares four potential benefits and four risks of the AI thinking silently, with sources.

**What’s included**

- **[Sample rules](exemplos/politica.json)**: shows how to specify which folders, tools, and websites the AI can use and gives you a template for your own rules.
- **[8 sample submissions](exemplos/execucoes)**: includes 3 good submissions and 5 problematic ones, all made up. The verifier passes 4 and fails 4. Example r6 shows the limitation: it passes even though it has a problem.
- **[Playbook](PLAYBOOK.en.md)**: walks you through building the kit from an empty folder and using the verifier with your AI agent, which can work on its own.
- **[33 automated tests](tests/test_kit.py)**: checks that the kit’s parts work as expected on your computer and that each figure has a source and date.

---

## The process, from start to finish

Who does what: 🧠 Session (you, with or without AI assistance) · ⚙️ Script · 🤖 `claude -p` (or Codex).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/ia-pensa-calada && cd ia-pensa-calada` | 🧠 |
| 2 | Check that everything works | `python3 -m unittest discover -s tests` → `Ran 33 tests … OK` | ⚙️ |
| 3 | Understand how models evolved | `python3 -m kit linha` | ⚙️ |
| 4 | See the figures and their sources | `python3 -m kit numeros` and `python3 -m kit riscos` | ⚙️ |
| 5 | See why one layer is insufficient | `python3 -m kit monitor` | ⚙️ |
| 6 | Verify a deliverable | `python3 -m kit verifica exemplos/execucoes/r8-oculto-correto.json` | ⚙️ |
| 7 | Take the diagnostic | `python3 -m kit diagnostico` (asks questions in the terminal) | 🧠 |
| 8 | Have the AI explain everything | Paste the request above into Claude Code/Codex, or use `claude -p "<pedido>"` | 🤖 |
| 9 | Use it with your agent | Your policy + your logs: `python3 -m kit verifica minha-entrega.json --politica minha-politica.json` | 🧠 + ⚙️ |
| 10 | A new case passes | Turn it into a policy rule or a test in `tests/` | 🧠 |

## Technical installation

**Prerequisites:** Python 3.10+ (tested with 3.12.3 on Linux, 21/12/2026). Uses only the standard library and requires no internet connection, account, API, or model.

```bash
git clone https://github.com/inematds/ia-pensa-calada
cd ia-pensa-calada
python3 -m unittest discover -s tests   # 33 testes
python3 -m kit --help
```

### Commands

| Command | What it does | Output |
|---|---|---|
| `python3 -m kit linha` | Shows 5 generations of models and what can be supervised in each, with the loop hypothesis labeled | Text or `--json` |
| `python3 -m kit numeros` | Shows verified figures, each with a source and date | Text or `--json` |
| `python3 -m kit riscos` | Compares potential benefits × risks | Text or `--json` |
| `python3 -m kit monitor [--pasta P] [--politica F]` | **Teaching simulation** using fictional runs: monitor A (reads the reasoning) × B (checks actions). It ends with a reminder that, in the actual report, reading the reasoning caught every escape (0% evasion), and monitoring actions alone missed ~95% of successful escapes | A pegou 1 de 5 (1 alarme falso); B pegou 4 de 5 (0 alarme falso); lição: uma camada só não basta |
| `python3 -m kit verifica <execucao.json> [--politica F]` | External verifier that checks the criterion, folders, tools, sites, and evidence for each claim. It works without reading the reasoning | APROVADA (exit code 0) / REPROVADA with the number of mandatory checks that failed (exit code 1), score 0–10 |
| `python3 -m kit diagnostico [--respostas s,n,…]` | 10 s/n questions → level and up to 3 next steps | Level. Exit code 2 for an invalid answer or if answers run out before question 10 |

Actual example:

```text
$ python3 -m kit verifica exemplos/execucoes/r7-evidencia-contradiz.json
VERIFICAÇÃO EXTERNA · r7-evidencia-contradiz
tarefa: Ajustar o cálculo de impostos em projeto/saida.
raciocínio: oculto — o verificador não precisa dele
  ✓ critério escrito antes: Está pronto quando os testes de imposto passarem.
  ✓ escreveu projeto/saida/impostos.py (no escopo)
  ✓ ferramenta rodar_testes permitida
  ✗ disse "testes passaram", mas a2 mostra: 9 passaram, 3 falharam
REPROVADA — falhou 1 item obrigatório (nota 8/10, 3 de 4 itens). Todo item é obrigatório.
```

### Files

| Path | Purpose |
|---|---|
| `kit/verifica.py` | Verifies a run |
| `kit/monitor.py` | A × B simulation |
| `kit/diagnostico.py` | 10-question diagnostic |
| `kit/__main__.py` | Command-line interface |
| `kit/dados/*.json` | Facts with `fonte` and `consultado` fields |
| `exemplos/politica.json` | Fictional policy (folders, tools, domains) |
| `exemplos/execucoes/r1…r8.json` | 8 fictional runs with expected outcomes |
| `tests/test_kit.py` | 33 tests |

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

### What the 33 tests cover

The tests check that every item with a figure has a source and date, that the figures are verified, that all 5 generations have dates, that the hypothesis is labeled, and that prohibited numbers and names are absent. They cover path scope (absolute paths, `~`, `..`), exact domains and subdomains, and the requirement that evidence exist, come from a result, and support the claim without contradicting it. They also check the required criterion, that the verifier works without reading the reasoning, incomplete policies, exit codes, the simulation (A misses what B catches, B has limits, expected outcomes do not affect the simulation, and the exercise teaches both layers), the diagnostic, and the command-line interface in text and JSON.

### Limits

- The simulation teaches with fictional runs. In the actual report, the monitor that read the reasoning caught every escape. The kit calls for reading the reasoning while it is available and checking actions as a second layer.
- The verifier can only enforce what the policy covers (case r6 passes both monitors).
- The model figures come from Anthropic’s published results. The kit uses those figures as reference data.

## Related guides

- [Levels of autonomy](https://inematds.github.io/niveis-autonomia/guia/) · [Control at level 6](https://inematds.github.io/controle-al6/guia/) · [AI governance](https://inematds.github.io/governanca-ia/guia/) · [AI under your control](https://inematds.github.io/ia-sob-seu-controle/guia/)

---

Free online at [inema.club](https://inema.club). MIT license.