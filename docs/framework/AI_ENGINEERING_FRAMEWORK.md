# Engineered AI Framework for Multi-Story Construction (Levels 0–4)

> **Source Basis:** This framework accompanies the 35-slide technical seminar deck in [`slides/`](../../slides/) and the runnable reference implementation in [`demo/`](../../demo/).

---

## 1. First Principles: Why Raw Chatbots Fail in Civil Engineering
Civil engineering is a **high-liability, life-safety, deterministic** domain. When senior engineers tested single-shot chatbots on structural design or BOQ generation, they rightly rejected them because:

| Engineering Requirement | Raw LLM Behavior (Probabilistic) | Failure Mode in Practice |
|:---|:---|:---|
| **Structural & Load Math** | Predicts plausible-looking numbers from token statistics | No equilibrium or FEA solver; fails punching shear & moment checks |
| **Statutory Code Compliance** | Blends IS, ACI, BS, and Eurocode from memory | Hallucinates clause numbers; misses local DC rules & NBC Part 4 egress |
| **Spatial & BIM Geometry** | Blind to DWG/IFC 3D coordinates | Misses column eccentricities, MEP duct clashes, and soffit clearances |
| **Project State Continuity** | Stateless across sessions | Cannot track 24-month critical path shifts, cube tests, or RFIs |
| **Liability & Auditability** | Unverified prose with no calculation trail | Unusable for GFC sign-off, RERA compliance, or peer review |

**Core Principle:** An LLM must act **only as the reasoning coordinator**—never as the calculator. All physics, geometry inspection, quantity takeoffs, and schedule math must be delegated to deterministic tools.

---

## 2. The Six Pillars of Autonomous Engineering AI

1. **Deep Reasoning Core:** Multi-step planning and hypothesis generation (e.g., tracing load paths through a podium transfer zone).
2. **Deterministic Tool Harness:** `IfcOpenShell` for 3D BIM inspection, Python/`OpenSeesPy` sandboxes for structural & BBS math, and ERP APIs for live material rates.
3. **4-Tier Agentic Memory:**
   - **Working Memory:** Active RFI, floor cycle, or clash under review.
   - **Episodic Memory:** Chronological site timeline (pour logs, 7/28-day cube tests, RMC transit delays).
   - **Semantic Memory:** Immutable statutory codes (`IS 456:2000`, `IS 1893:2016`, `IS 1200`, `IS 2502`, `NBC 2016`) and firm SOPs.
   - **Spatial Graph Memory:** Topological relationships (`Column C4 -> Beam B12 -> Slab S1 -> HVAC Duct D04`).
4. **Multi-Agent Specialization:** Distinct agents with competing objectives (Structural Safety vs. MEP Headroom vs. QS Cost vs. Site PM Constructability) mirroring real site coordination meetings.
5. **Deterministic Guardrails & Interlocks:** Strict Pydantic schemas (`rebar_dia ∈ {8,10,12,16,20,25,32}`), runtime code assertions (`steel_ratio <= 0.04`), and mandatory human **Professional Engineer (PE) Sign-Off** before GFC release.
6. **Continuous Evaluation Harness (Evals):** Regression benchmarking against completed historical projects before deploying any model or prompt change.

---

## 3. The 5-Level Maturity Curve & Slide Mapping

| Level | Slides | Architecture Added | Math & Code Reliability | Role in Project Delivery |
|:---|:---:|:---|:---|:---|
| **Level 0: Single-Shot** | 4–5 | Raw prompt only; zero context or tools | Unacceptable (hallucinates values & codes) | None — unsafe for engineering use |
| **Level 1: Domain RAG** | 6–8 | Hybrid search (BM25 + Vector + Docling) over IS/NBC & Geotech | High citation precision; zero math ability | Read-only Code & Tender Spec Auditor |
| **Level 2: Tool Harness** | 9–12 | `IfcOpenShell` + Python math sandbox + ERP APIs | 100% deterministic math via verified scripts | Automated BOQ, BBS, Shear & CPM Analyst |
| **Level 3: Multi-Agent + Memory** | 13–17 | Specialist agents + 4-tier project memory | Cross-discipline clash & value engineering | Digital PMO (Design, Progress EVM, QA/QC) |
| **Level 4: Production Harness** | 18–20 | Pydantic schemas, interlocks, Evals & PE gate | Auditable, regression-tested, zero illegal dims | Production-ready GFC & Site QA/QC Co-Pilot |

---

## 4. Human vs. AI Responsibility & Evaluation (Eval) Matrix

Civil construction is a **mission-critical, life-safety discipline**—AI must never be mistaken for an autonomous replacement for engineering judgment. Across Levels 1–4, **Evaluation (Eval) is strictly a human responsibility**:

| Level | What AI Is Expected to Do | What the Human Engineer Owns | Human Eval Responsibility (Plain Language) |
|:---|:---|:---|:---|
| **Level 1 (RAG)** | Search IS/NBC/Geotech PDFs, cite clauses, abstain when data is missing | Curate current codes, verify printed standards, supply site loads/SBC | Test AI on 100 real code & tender questions with known answers; verify **0 fabricated clauses** |
| **Level 2 (Tools)** | Parse IFC4 offsets, run Python shear/BBS/CPM scripts, pull ERP rates | Approve formulas, cross-check against `ETABS`/`STAAD`, own procurement | Run AI takeoffs on 5–10 completed projects; verify **<= 1.5% BOQ variance** vs. certified bills |
| **Level 3 (Agents)** | Simulate Structural/MEP/QS trade-offs, structure DPRs to EVM, flag photo defects | Chair site meetings, physically inspect rebar/pours, manage contractors | Grade whether AI compromises & cold-joint alerts match Senior PM judgment (**>= 96% clash recall**) |
| **Level 4 (Guardrails)** | Block illegal rebar/clearances, run regression checks, assemble audit dossiers | Define safety thresholds, update tests for code revisions, stamp `GFC` | Own the "cube test" regression suite before any model/prompt update; retain **100% PE liability** |

---

## 5. Reference Case Study: "Skyline Enclave" (14F + 2B RCC Complex)
- **Scale:** 2,40,000 sq.ft BUA, 3 Towers, Seismic Zone III (`IS 1893:2016`), SBC = 280 kN/m² @ 6.0m (`BH-02`).
- **Materials & Formwork:** M40 (columns/transfer), M30 (slabs), Fe550D TMT, Aluminum Formwork (7-day typical floor cycle).
- **Critical Bottleneck:** Level 1 podium transfer zone where 8 upper columns are offset **1.60m** from the basement grid ($P = 8,400\text{ kN} \Rightarrow M = 13,440\text{ kNm}$), intersecting an **800×500mm HVAC trunk** above a **2.40m** municipal basement drive-aisle clearance.

### Quantified Progression Across the 5 Lifecycle Workflows
1. **Blueprint & GFC Prep:** Level 0 guesses a 750mm slab (punching shear failure). Level 2 detects exact 1.60m eccentricity from IFC and proves inadequacy. Level 3 resolves the HVAC clash via a **1,500mm inverted upstand transfer beam + 300mm slab**.
2. **Material Planning (BOQ & BBS):** Level 2 automates `IS 1200` concrete takeoff (312 m³) and `IS 2502` 12m cutting-stock BBS optimization, cutting rebar offcut scrap from **4.8% to 1.9%**. Level 3's upstand beam reduces concrete from 312 m³ to 184 m³, saving **₹9.4 Lakhs** net on one podium bay.
3. **Project Plan & 4D CPM:** Level 2 validates WBS critical path and enforces `IS 456 Table 11` prop stripping times (14 days for transfer/heavy spans). Level 3 adds 4 curing days & thermocouple monitoring ($\Delta T \le 20^\circ\text{C}$ per `IS 10262`).
4. **Construction Progress (EVM):** Level 3 converts WhatsApp voice notes and RMC delivery challans into live Earned Value metrics (`SPI = 0.92`, `CPI = 0.95`) and flags a 45-minute RMC transit delay as a cold-joint risk.
5. **Defect Finding & QA/QC:** Level 3 performs pre-pour cover-block/sleeve checks (blocking pour permit before concrete) and post-pour honeycombing NCR tracking mapped to Grid/Floor for the 5-year RERA defect-liability window.
