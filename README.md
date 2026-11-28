<div align="center">

# S M Nazmuz Sakib

**GitHub: [@Sakibpedia](https://github.com/Sakibpedia)** — building AI-assisted developer tools, open-source fixes, and Bengali-language games.

[![Follow](https://img.shields.io/github/followers/Sakibpedia?style=social&label=Follow)](https://github.com/Sakibpedia)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Go](https://img.shields.io/badge/Go-learning-00ADD8?logo=go&logoColor=white)
![Godot](https://img.shields.io/badge/Godot-4-478CBF)

</div>

## Featured: ContextPack

[**ContextPack**](https://github.com/Sakibpedia/contextpack) turns a repository into one LLM-ready context file — with secrets redacted, a token budget, and **zero dependencies**.

```bash
git clone https://github.com/Sakibpedia/contextpack.git && cd contextpack
python -m contextpack /path/to/repo --max-tokens 12000 --out context.md
```

19 unit tests · GitHub Actions on Python 3.10–3.12 · MIT.

Two more original AI engines, also dependency-free:

| Tool | What it is |
|---|---|
| [**PocketRAG**](https://github.com/Sakibpedia/pocket-rag) | Local RAG: paragraph-aware chunking, BM25 from scratch, `[file:line]` citations, bring-your-own-model — 16 tests |
| [**AgentKit**](https://github.com/Sakibpedia/agentkit) | Agent runtime with tool registry, guardrails, step/call budgets, memory and full traces — 22 tests |

Together: **57 unit tests** across three AI + dev repos.

## What I'm working on

- **AI + developer tooling** — making repositories safe and cheap to feed into LLMs. ContextPack is the first release.
- **Open source** — hunting down real bugs in popular projects and shipping tested fixes (log below).
- **Bengali-language games** — small Godot 4 games built on real OpenStreetMap data from neighbourhoods in Dhaka.
- **Design & visualisation** — Python-based architectural and interior-design studies.

## Open source contributions

PRs are open and under review; I keep this log current as they land.

| Project | PR | What it changed |
|---|---|---|
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre/pull/7156) | #7156 | Fixed Windows wizard tests: scoped socket guard to `socketpair()`, kept outbound blocking. Greptile review 5/5, 14 tests + mypy clean |
| [codewithsadee/foodie](https://github.com/codewithsadee/foodie/pull/14) | #14 | Merged two unthrottled scroll handlers into one passive, rAF-throttled pipeline with a 6-test suite |
| [zonayedpca/AlgoDS.js](https://github.com/zonayedpca/AlgoDS.js/pull/5) | #5 | Added a typed, pure library API (+752 lines, 41 tests) and fixed five data-structure bugs |
| [mrhm-dev/full-stack-army](https://github.com/mrhm-dev/full-stack-army/pull/141) | #141 | Replaced dead diagram hotlinks with self-contained SVGs in the SDLC lesson |
| [obra/superpowers](https://github.com/obra/superpowers/issues/2757) | report | Reproduced and verified two visual-companion bugs on Windows with Node 22; fix branch ready |

## Selected projects

| Project | What it is |
|---|---|
| [contextpack](https://github.com/Sakibpedia/contextpack) | Repository → LLM context bundle, with secret redaction and token budgeting |
| [pocket-rag](https://github.com/Sakibpedia/pocket-rag) | Local RAG engine with BM25 ranking and source citations |
| [agentkit](https://github.com/Sakibpedia/agentkit) | Guardrailed agent runtime with memory, budgets and traces |
| [igi3-2d](https://github.com/Sakibpedia/igi3-2d) | Top-down Bengali stealth campaign with 15 missions set in a real Dhaka neighbourhood (Godot 4) |
| [igi3-2-5d](https://github.com/Sakibpedia/igi3-2-5d) | Oblique 2.5D stealth campaign built from OpenStreetMap data |
| [igi3-sontek-kajla](https://github.com/Sakibpedia/igi3-sontek-kajla) | 15 Bengali stealth missions in a dense Dhaka colony |
| [kajla-night-market-tycoon](https://github.com/Sakibpedia/kajla-night-market-tycoon) | Market simulation across 15 business nights, with real Dhaka geography |
| [mirpur12-flood-response](https://github.com/Sakibpedia/mirpur12-flood-response) | 2.5D emergency rescue game on the streets of Mirpur 12 |
| [nikunja-bazaar-rpg](https://github.com/Sakibpedia/nikunja-bazaar-rpg) | Market RPG with XP, skills, quests and 15 nights |

## Stack

Python · JavaScript · TypeScript · Go · GDScript · Godot 4 · OpenStreetMap · GitHub Actions

## Get in touch

- GitHub: [@Sakibpedia](https://github.com/Sakibpedia)
- Email: [sakibpedia@gmail.com](mailto:sakibpedia@gmail.com)

---

*This repo doubles as my GitHub profile README.*
