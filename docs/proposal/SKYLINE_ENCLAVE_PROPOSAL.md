# Implementation Proposal: 90-Day AI Engineering Rollout for Builders, PMCs & Consultants

> **Target Audience:** Housing society developers, multi-story residential/commercial builders, Project Management Consultancies (PMCs), and structural engineering firms.  
> **Slides Reference:** Slides 19–22 of [`Engineered_AI_Civil_Engineering_Seminar.pdf`](../../slides/Engineered_AI_Civil_Engineering_Seminar.pdf).

---

## 1. Objective
To deploy a **private, auditable, zero-vendor-lock-in AI engineering harness** that eliminates on-site rework, reduces steel/concrete wastage, and protects legal liability—without disrupting existing site supervision workflows.

---

## 2. Pre-Deployment Evaluation Benchmarks (The "Cube Test" for AI)
Just as concrete is tested at 7 and 28 days before trusting a slab, the AI system must pass **4 automated regression benchmarks** against **10 completed historical projects** before live site use:

| Benchmark | Ground Truth | Pass Threshold |
|:---|:---|:---|
| **1. GFC Clash Recall** | 50 known historical clashes across 10 past projects | $\ge 96\%$ clashes detected pre-GFC |
| **2. BOQ & BBS Accuracy** | Final certified contractor bills & actual steel tonnage | Within $\pm 1.5\%$ of certified final bill |
| **3. Code Citation Precision** | 200 statutory queries (`IS 456`, `IS 1893`, `NBC 2016`) | $100\%$ real clauses ($0$ hallucinations) |
| **4. CPM Schedule Realism** | As-built Primavera P6 baselines | Critical path variance $\le 3$ days |

---

## 3. 90-Day Phased Rollout Plan

### Phase 1 (Days 1–30): Data Hygiene & Level 1 Code Auditor
- **Actions:**
  - Mandate OpenBIM (`IFC4`) export alongside 2D DWGs from architectural and MEP consultants.
  - Index statutory codes (`IS 456:2000`, `IS 1893:2016`, `IS 1200`, `NBC 2016`), firm QA/QC SOPs, and 5 past projects into a private VPC vector store (`Qdrant` + `Docling`).
- **Deliverable:** Internal **Cited Code & Tender Spec Auditor** for design and estimation teams.

### Phase 2 (Days 31–60): Tool Harness & Level 2–3 Pilot
- **Actions:**
  - Connect `IfcOpenShell` geometry parser, deterministic Python BOQ/BBS cutting-stock scripts, and ERP rate cards.
  - Run the Evaluation Harness against 10 completed projects until BOQ variance is $\le 1.5\%$.
  - Execute a **parallel shadow pilot** on 1 live podium/tower GFC package (comparing AI clash & BBS findings against manual review).
- **Deliverable:** Verified GFC Clash & Value-Engineering Dossier + Optimized 12m Rebar BBS.

### Phase 3 (Days 61–90): Site Progress (EVM), QA/QC & PE Governance
- **Actions:**
  - Roll out mobile voice-note DPR & batching-plant challan capture for site supervisors (no complex ERP typing required).
  - Enable pre-pour rebar/cover/sleeve photo verification and geo-tagged NCR tracking for RERA compliance.
  - Formalize the **Cryptographic PE Sign-Off Gate** (`DRAFT` → human PE review & signature → `GFC`).
- **Deliverable:** Live SPI/CPI EVM dashboard and 5-year RERA digital audit ledger.

---

## 4. Security, Privacy & Liability Guarantees
1. **Zero Public Model Training:** All drawings, BOQs, and rate cards stay within firm-controlled VPC/on-premise infrastructure.
2. **Role-Based Access Control (RBAC):** Site contractors access GFC & QA/QC checklists; only Directors access margin and ERP cost data.
3. **Human-in-the-Loop Legal Boundary:** AI never signs drawings or releases payments. Every GFC drawing requires explicit human Chartered/Professional Engineer (PE) sign-off.
