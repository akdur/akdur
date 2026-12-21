# Arun Kumar Duraipandian

**Principal Software & Site Reliability Engineer | Deterministic & Agentic Reliability Systems, Distributed Cloud Platforms (17 years)**

[LinkedIn](https://www.linkedin.com/in/arunkduraipandian/) · [Email](mailto:arukdpn@gmail.com)

## Current role

Principal Technical Specialist at Persistent Systems Limited (formerly Principal SRE & Technical Lead at IBM). Continuing Principal-level platform reliability architecture and AI-driven SRE modernization across enterprise multi-cloud SaaS offerings on AWS and IBM Cloud.

## Engineering thesis

Enforce deterministic software engineering where the decision must be repeatable and auditable: rule-based Python pipelines, async validators, and GitOps / observability-as-code. Apply guardrailed LLM reasoning where investigation requires correlating unstructured evidence: multi-agent MCP incident investigation with namespace isolation, confidence-gated fallback, controlled writes, and an audit ledger.

## Featured engineering systems

### Deterministic Vulnerability Triage Engine
Stdlib-only Python. 178 rules, 328 aliases, 22 tests, zero LLM. Classified 19,350 of 19,534 findings (99.1%) across 2,149 devices and 226 tenants. Produced 226 per-tenant JSON patch plans. Runtime under 30 seconds versus 2–4 hours of manual triage.

### Async Post-Maintenance Health Validator
Python `asyncio`/`aiohttp`. 37 endpoints, concurrency cap 10, timestamped JSON audit output. Adopted across 4 of 6 offerings as recovery verification.

### Guardrailed Agentic Incident Systems — SRE CortexAI & SREFlow
Python, MCP, LangGraph. Supervisor plus 7 specialist agents. 22-tool MCP server. Namespace isolation, confidence-gated fallback, controlled writes, PostgreSQL audit ledger. RCA 45–60 min → ~7 min. 60% MTTR reduction. Investigations under 2 minutes. More than 50% org adoption. Milvus RAG.

### Telemetry Forensics & Observability-as-Code
Multi-layer latency decomposition cutting server upload time 54–72% via REST → Java MTOM. Python/Instana API audit of 584 alerts and 816 synthetics reaching 85% coverage. 4 Grafana dashboards-as-code / 48 panels and 54 Loki alerts. Portfolio mean MTTD 8.8h → 2.4h; change-caused incidents 56.6% → 42.4%. Argo CD / Tekton GitOps and Blue-Green DNS-revert rollback. Multi-region DR across AWS and IBM Cloud.

## Technical stack

**Languages and services:** Python, asyncio/aiohttp, FastAPI, Bash, Java, SQL  
**Platforms:** Kubernetes, OpenShift (ROSA/ROKS), Argo CD, Tekton, AWS, IBM Cloud  
**Observability:** Instana, Prometheus, Grafana, Loki, OpenSearch  
**Agentic systems:** LangGraph, MCP, Milvus  
**Data and messaging:** PostgreSQL, MongoDB Atlas, Redis, Amazon MSK/Kafka

## Certifications and recognition

- CKA (The Linux Foundation)
- Claude Certified Architect - Foundations
- IBM Cloud Pak for Automation Architect
- IBM Entrepreneur Award (2nd Place, 2025)
- IBM SRE-AI Guild Selected Project
- IBM Client & Partner Success Award
- IBM Outstanding Technical Achievement Award
- IBM Mentor Badge
