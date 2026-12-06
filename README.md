# A14CivilENG — Engineered AI Systems for Multi-Story Construction

> **DISCLAIMER & NO-GUARANTEE NOTICE:**  
> Everything in this repository is **100% open source** and provided **"AS IS" without warranty or guarantee of any kind**. It is **not a substitute for a licensed Professional Engineer (PE) / Chartered Structural Engineer**. AI systems must **never** autonomously stamp or release "Good For Construction" (GFC) drawings. Read the full [`DISCLAIMER.md`](DISCLAIMER.md) before use.

---

## 1. Why Single-Shot Prompting Fails in Civil Engineering

Civil engineering and multi-story construction is a **serious, life-safety, high-liability business**. Unlike writing marketing copy or drafting a quick email, an error in a transfer beam, a missed MEP clash in a basement driveway, or a miscalculated Bar Bending Schedule (BBS) carries real physical, financial, and legal consequences.

Many experienced civil engineers, structural consultants, and builders tried typing a quick question into a standard AI chatbot—asking for a slab thickness, a Bill of Quantities (BOQ), or a building code check—and rightly walked away unimpressed. A raw language model does not understand physics, cannot read CAD/BIM geometry, has no memory of yesterday's concrete pour on site, and blends building codes from different countries out of memory. **Single-shot prompting will never work for real construction delivery.**

Using AI responsibly in construction requires a **well-thought-out engineering strategy**—treating the AI model not as an all-knowing oracle, but as a reasoning coordinator wrapped inside real engineering infrastructure.

---

## 2. Our Approach: The Framework in Plain Language

Instead of relying on one-off prompts, this repository lays out a practical, **5-level progression framework** that mirrors how a real engineering office operates:

1. **Ground the AI in Your Real Standards (Domain RAG):** Before the AI answers anything, we connect it to your actual statutory codes (`IS 456:2000`, `IS 1893:2016`, `IS 1200`, `IS 2502`, `NBC 2016`), borehole/geotechnical reports, and tender specifications—and instruct it to say *"insufficient data"* rather than guess.
2. **Give the AI Real Calculators & Drawings (Deterministic Tool Harness):** An AI language model must **never** do structural math in its head. We wire it to deterministic tools—OpenBIM (`IFC`) parsers to read exact 3D column/slab coordinates, Python math sandboxes to compute moments, shear, BBS cutting lengths, and Critical Path Method (CPM) schedules, and ERP databases for live material rates.
3. **Simulate Your Project Team & Keep Site Memory (Multi-Agent + Memory):** Construction projects span years and involve competing priorities. We split the AI into specialist roles—Structural, MEP, Quantity Surveying (QS), and Site PM—backed by a shared project memory of daily pour logs, concrete cube tests, and drawing topology, so conflicts (like an HVAC duct clashing with a podium transfer beam) are resolved *before* concrete is poured.
4. **Enforce Hard Safety Guardrails & Historical Testing (Evals & PE Sign-Off):** Before trusting any output, strict programmatic rules block non-standard rebar sizes or unsafe clearances, automated benchmarks test the system against completed past projects, and a **licensed Professional Engineer (PE) must review and sign off** before any drawing is marked *Good For Construction (GFC)*.

> **Setting Right Expectations — Human Responsibility & Evaluation (Eval):**  
> Civil engineering is **mission-critical and life-threatening**. AI **never** replaces the civil engineer, site supervisor, or licensed PE. Across Levels 1–4, **Evaluation (Eval) is 100% a human responsibility**: just as we test concrete cubes at 7 and 28 days before trusting a slab, human engineers define the gold-standard test cases, grade the AI against completed projects and manual `ETABS`/`STAAD` checks, inspect the physical site, and hold sole legal authority to sign off GFC drawings.

**Want to dive deeper?**
- Read the complete technical breakdown in **[`docs/framework/AI_ENGINEERING_FRAMEWORK.md`](docs/framework/AI_ENGINEERING_FRAMEWORK.md)**
- Review the 90-day rollout plan for builders and PMCs in **[`docs/proposal/SKYLINE_ENCLAVE_PROPOSAL.md`](docs/proposal/SKYLINE_ENCLAVE_PROPOSAL.md)**
- Browse the full 35-slide seminar deck in **[`slides/`](slides/)** or run the working code in **[`demo/`](demo/)**

---

## 3. Repository Structure & Logical Flow

```text
A14CivilENG/
├── README.md                                  # Overview, objective, attributions, license & quickstart
├── DISCLAIMER.md                              # Engineering liability notice, no-warranty & PE boundary
├── LICENSE                                    # Dual License: CC BY 4.0 (docs/slides) + MIT (demo code)
├── slides/                                    # 35-Slide Executive Technical Seminar Deck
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

## 4. Framework & Proposal Summary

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
Full 35-slide executive presentation available in both [PDF](slides/Engineered_AI_Civil_Engineering_Seminar.pdf) and [PPTX](slides/Engineered_AI_Civil_Engineering_Seminar.pptx) formats.

---

## 5. Working Demo (Levels 0 → 4)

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

## 6. Third-Party Open-Source Tools & Attributions

> **IMPORTANT:** The external open-source tools recommended in our architecture are **not our code**. They are built and maintained by their respective open-source communities and governed by their own licenses. Full links, licenses, and attributions are documented in [`docs/OPEN_SOURCE_TOOLS.md`](docs/OPEN_SOURCE_TOOLS.md).

Recommended ecosystem tools include:
- **BIM & CAD:** [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) (`LGPL-3.0`), [BIMserver](https://github.com/opensourceBIM/BIMserver) (`AGPL-3.0`), [FreeCAD](https://github.com/FreeCAD/FreeCAD) (`LGPL-2.0+`)
- **Structural & Math:** [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) (`BSD-3-Clause`), [pycalculix](https://github.com/spacether/pycalculix) (`MIT`), [SciPy](https://github.com/scipy/scipy) (`BSD-3-Clause`)
- **Document Parsing & OCR:** [Docling](https://github.com/DS4SD/docling) (`MIT`), [Surya](https://github.com/VikParuchuri/surya) (`GPL-3.0`)
- **Agentic Orchestration & Evals:** [LangGraph](https://github.com/langchain-ai/langgraph) (`MIT`), [AutoGen](https://github.com/microsoft/autogen) (`MIT`), [DSPy](https://github.com/stanfordnlp/dspy) (`MIT`), [Pydantic](https://github.com/pydantic/pydantic) (`MIT`)
- **Memory & Search:** [Neo4j](https://github.com/neo4j/neo4j) (`GPL-3.0`), [Qdrant](https://github.com/qdrant/qdrant) (`Apache-2.0`)

---

## 7. License

- **Documentation, Slides, Framework & Proposal (`docs/`, `slides/`, `README.md`):** Licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.
- **Reference Demo Code (`demo/`):** Licensed under the **MIT License**.

See [`LICENSE`](LICENSE) for full details.
