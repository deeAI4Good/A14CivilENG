# Recommended Third-Party Open-Source Ecosystem & Attributions

> **ATTRIBUTION & OWNERSHIP NOTICE:**  
> **None of the tools listed below are our code.** All projects, repositories, trademarks, and source code belong strictly to their respective original authors, contributors, and maintainers. We include them here solely as educational and architectural recommendations for building deterministic, vendor-neutral AI systems in civil engineering. Always review each project's official repository and license terms before adopting it in production.

---

## 1. BIM, Geometry & CAD Engines

| Tool | Official Repository / Website | Typical License | Role in Civil Engineering AI Harness |
|:---|:---|:---|:---|
| **IfcOpenShell** | https://github.com/IfcOpenShell/IfcOpenShell<br>https://ifcopenshell.org | LGPL-3.0 | Open-source C++ / Python library to parse, query, and inspect OpenBIM (`IFC2x3` / `IFC4`) models—extracting 3D column/beam coordinates, clearances, and quantities without proprietary licenses. |
| **BIMserver** | https://github.com/opensourceBIM/BIMserver<br>https://bimserver.org | AGPL-3.0 | Open-source Building Information Model server for storing, versioning, merging, and querying multi-discipline IFC models. |
| **FreeCAD** | https://github.com/FreeCAD/FreeCAD<br>https://www.freecad.org | LGPL-2.0+ | Parametric 3D CAD modeler with a full Python API, enabling programmatic geometry checks and spatial clearance verification. |

## 2. Structural Analysis & Deterministic Math Sandboxes

| Tool | Official Repository / Website | Typical License | Role in Civil Engineering AI Harness |
|:---|:---|:---|:---|
| **OpenSeesPy** | https://github.com/zhuminjie/OpenSeesPy<br>https://openseespydoc.readthedocs.io | BSD-3-Clause / OpenSees | Python interface to the Open System for Earthquake Engineering Simulation (UC Berkeley), enabling scriptable non-linear seismic and structural finite element analysis. |
| **pycalculix** | https://github.com/spacether/pycalculix | MIT | Python library to build, solve, and query 2D finite element models via CalculiX. |
| **SciPy / NumPy** | https://github.com/scipy/scipy<br>https://scipy.org | BSD-3-Clause | Deterministic numerical optimization (e.g., IS 2502 Bar Bending Schedule 12m cutting-stock optimization, CPM critical path math). |

## 3. Document Ingestion & Engineering OCR

| Tool | Official Repository / Website | Typical License | Role in Civil Engineering AI Harness |
|:---|:---|:---|:---|
| **Docling** | https://github.com/DS4SD/docling | MIT | Document-intelligence parser capable of extracting complex multi-column tables from IS/NBC code PDFs, tender specs, and geotechnical reports without breaking table structure. |
| **Surya** | https://github.com/VikParuchuri/surya | GPL-3.0 (weights/code) | Multilingual OCR and document layout analysis for scanned drawings, batching plant delivery challans, and municipal notices. |

## 4. Agentic Orchestration, Evals & Guardrails

| Tool | Official Repository / Website | Typical License | Role in Civil Engineering AI Harness |
|:---|:---|:---|:---|
| **LangGraph** | https://github.com/langchain-ai/langgraph | MIT | Framework for stateful, cyclical multi-agent workflows (e.g., Structural vs. MEP vs. QS negotiation loops) with persistent checkpoints and human-in-the-loop PE approval gates. |
| **Microsoft AutoGen** | https://github.com/microsoft/autogen | MIT / CC-BY-4.0 | Multi-agent conversation and tool-execution framework for collaborative engineering review workflows. |
| **DSPy** | https://github.com/stanfordnlp/dspy | MIT | Stanford NLP framework for compiling structured prompts and running automated mathematical/assertion-based regression evaluations (Evals). |
| **Pydantic** | https://github.com/pydantic/pydantic | MIT | Strict runtime schema validation used as a deterministic guardrail to block hallucinated rebar diameters, concrete grades, or illegal clearances. |

## 5. Memory, Vector Retrieval & Spatial Topology

| Tool | Official Repository / Website | Typical License | Role in Civil Engineering AI Harness |
|:---|:---|:---|:---|
| **Neo4j** | https://github.com/neo4j/neo4j<br>https://neo4j.com | GPL-3.0 (Community) | Graph database for mapping building spatial topology (`Column` → `SUPPORTS` → `Beam` → `CARRIES` → `Slab` → `HOUSES` → `HVAC Duct`) for instant clash/blast-radius queries. |
| **Qdrant** | https://github.com/qdrant/qdrant<br>https://qdrant.tech | Apache-2.0 | High-performance vector search engine supporting hybrid search (BM25/sparse + dense vectors) and metadata filtering for IS/NBC clause retrieval. |
