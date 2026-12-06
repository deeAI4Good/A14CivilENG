# A14CivilENG — Engineered AI Systems for Multi-Story Construction

> **DISCLAIMER & NO-GUARANTEE NOTICE:**  
> Everything in this repository is **100% open source** and provided **"AS IS" without warranty or guarantee of any kind**. It is **not a substitute for a licensed Professional Engineer (PE) / Chartered Structural Engineer**. AI systems must **never** autonomously stamp or release "Good For Construction" (GFC) drawings. Read the full [`DISCLAIMER.md`](DISCLAIMER.md) before use.

---

## 1. Objective

Civil engineers, structural consultants, and real estate builders rightly dismissed single-shot chatbots ("ChatGPT 1.0") because raw language models hallucinate structural math, invent building code clauses, and lack awareness of 3D geometry or site state.

**The objective of `A14CivilENG`** is to demonstrate—from first principles—how modern AI transitions from an unreliable chatbot into an **Engineered AI System** wrapped in:
1. **Domain RAG** grounded in statutory codes (`IS 456:2000`, `IS 1893:2016`, `IS 1200`, `IS 2502`, `NBC 2016`) and geotechnical reports.
2. **Deterministic Tool Harnesses** (`IfcOpenShell` BIM parsing, Python/`OpenSeesPy` math sandboxes, ERP rate APIs)—ensuring **zero arithmetic in neural weights**.
3. **4-Tier Agentic Memory & Multi-Agent Collaboration** (Structural vs. MEP vs. QS vs. Site PM) across the 24-month construction lifecycle.
4. **Production Guardrails, Regression Evals & Human PE Sign-Off Gates**.

---

## 2. Repository Structure & Logical Flow

```text
A14CivilENG/
├── README.md                                  # Overview, objective, attributions, license & quickstart
├── DISCLAIMER.md                              # Engineering liability notice, no-warranty & PE boundary
├── LICENSE                                    # Dual License: CC BY 4.0 (docs/slides) + MIT (demo code)
├── slides/                                    # 22-Slide Executive Technical Seminar Deck
│   ├── Engineered_AI_Civil_Engineering_Seminar.pdf
│   └── Engineered_AI_Civil_Engineering_Seminar.pptx
├── docs/
│   ├── framework/
│   │   └── AI_ENGINEERING_FRAMEWORK.md        # 5-Level Maturity Curve, 6 Pillars & Skyline Enclave specs
│   ├── proposal/
│   │   └── SKYLINE_ENCLAVE_PROPOSAL.md        # 90-Day Rollout Proposal, Eval Benchmarks & Governance
│   └── OPEN_SOURCE_TOOLS.md                   # Third-party open-source tools, URLs & attributions
└── demo/                                      # Runnable Python 3.9+ Reference Demo (Zero external API keys)
    ├── skyline_models.py                      # Domain dataclasses & safety constants
    ├── level1_rag.py                          # Hybrid RAG citation & explicit abstention
    ├── level2_tools.py                        # IFC eccentricity, shear math, IS 2502 BBS 12m optimizer, CPM
    ├── level3_agents.py                       # Multi-agent podium debate (-INR 9.4L) & DPR-to-EVM parser
    ├── level4_guardrails.py                   # Strict schema interlocks, Eval harness & PE Sign-Off Gate
    ├── run_demo.py                            # End-to-end Levels 0 -> 4 CLI runner
    └── test_demo.py                           # Unit test suite (unittest)
```

---

## 3. Framework & Proposal Summary

### A. Architectural Framework ([`docs/framework/AI_ENGINEERING_FRAMEWORK.md`](docs/framework/AI_ENGINEERING_FRAMEWORK.md))
Walks through the **"Skyline Enclave"** case study (**14-story + 2-basement RCC residential/commercial complex, 2,40,000 sq.ft BUA, Seismic Zone III**) across **5 lifecycle workflows**:
- **Blueprint & GFC Prep:** Detecting 1.60m column eccentricity ($M = 13,440\text{ kNm}$) and resolving podium HVAC clashes.
- **Material Planning (BOQ & BBS):** `IS 1200` concrete takeoffs and `IS 2502` 12m rebar cutting-stock optimization.
- **Project Plan & 4D CPM:** Validating WBS critical paths against `IS 456 Table 11` prop stripping times.
- **Construction Progress (EVM):** Converting unstructured site voice notes/challans into live `SPI`/`CPI` and cold-joint alerts.
- **Defect Finding & QA/QC:** Pre-pour rebar/cover/sleeve gatekeeping and 5-year RERA defect-liability tracking.

### B. Implementation Proposal ([`docs/proposal/SKYLINE_ENCLAVE_PROPOSAL.md`](docs/proposal/SKYLINE_ENCLAVE_PROPOSAL.md))
A pragmatic **90-day phased rollout** for builders, PMCs, and structural firms, gated by pre-deployment regression Evals ($\ge 96\%$ GFC clash recall, $\pm 1.5\%$ BOQ variance against certified bills) and a mandatory human PE signature gate.

### C. Seminar Slides ([`slides/`](slides/))
Full 22-slide executive presentation available in both [PDF](slides/Engineered_AI_Civil_Engineering_Seminar.pdf) and [PPTX](slides/Engineered_AI_Civil_Engineering_Seminar.pptx) formats.

---

## 4. Working Demo (Levels 0 → 4)

The [`demo/`](demo/) directory provides a self-contained Python 3.9+ reference implementation using only the Python standard library (no paid API keys required).

```bash
cd demo
python3 run_demo.py
python3 -m unittest test_demo.py -v
```

**What the demo executes:**
1. **Level 1:** Retrieves `IS 456` / `NBC 2016` clauses and abstains when 3D geometry is missing.
2. **Level 2:** Computes exact column eccentricity (`1.6 m`), transfer moment (`13,440 kNm`), `750mm` slab punching shear failure, `IS 2502` 12m rebar cutting-stock optimization (`0.83%` waste), and `105-day` CPM critical path.
3. **Level 3:** Runs the Structural vs. MEP vs. QS vs. Site PM debate resolving the podium transfer clash via an inverted upstand beam (**INR 9,40,000 net material saving**), plus site DPR-to-EVM (`SPI=0.92`, `CPI=0.95`, 45-min RMC cold-joint alert).
4. **Level 4:** Blocks hallucinated `30mm` rebar via runtime guardrails, runs the historical Eval benchmark (`98.0%` clash recall, `1.09%` max BOQ variance), and enforces the cryptographic **PE Sign-Off Gate** (`DRAFT` → `GFC`).

---

## 5. Third-Party Open-Source Tools & Attributions

> **IMPORTANT:** The external open-source tools recommended in our architecture are **not our code**. They are built and maintained by their respective open-source communities and governed by their own licenses. Full links, licenses, and attributions are documented in [`docs/OPEN_SOURCE_TOOLS.md`](docs/OPEN_SOURCE_TOOLS.md).

Recommended ecosystem tools include:
- **BIM & CAD:** [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) (`LGPL-3.0`), [BIMserver](https://github.com/opensourceBIM/BIMserver) (`AGPL-3.0`), [FreeCAD](https://github.com/FreeCAD/FreeCAD) (`LGPL-2.0+`)
- **Structural & Math:** [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) (`BSD-3-Clause`), [pycalculix](https://github.com/spacether/pycalculix) (`MIT`), [SciPy](https://github.com/scipy/scipy) (`BSD-3-Clause`)
- **Document Parsing & OCR:** [Docling](https://github.com/DS4SD/docling) (`MIT`), [Surya](https://github.com/VikParuchuri/surya) (`GPL-3.0`)
- **Agentic Orchestration & Evals:** [LangGraph](https://github.com/langchain-ai/langgraph) (`MIT`), [AutoGen](https://github.com/microsoft/autogen) (`MIT`), [DSPy](https://github.com/stanfordnlp/dspy) (`MIT`), [Pydantic](https://github.com/pydantic/pydantic) (`MIT`)
- **Memory & Search:** [Neo4j](https://github.com/neo4j/neo4j) (`GPL-3.0`), [Qdrant](https://github.com/qdrant/qdrant) (`Apache-2.0`)

---

## 6. License

- **Documentation, Slides, Framework & Proposal (`docs/`, `slides/`, `README.md`):** Licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.
- **Reference Demo Code (`demo/`):** Licensed under the **MIT License**.

See [`LICENSE`](LICENSE) for full details.
