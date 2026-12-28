<div align="center">
  <img src="./assets/hero-banner.svg" width="100%" alt="Anushka Dhiman, Software, AI and Data Engineer. Animated panel of results measured on my own evals and benchmarks." />
  <br /><br />
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&pause=1200&color=0E9AA7&center=true&vCenter=true&width=900&height=40&lines=Evaluation-driven+RAG+and+agents;SQL+guardrails+that+fail+closed;Serverless+AWS+lakehouses;Upstream+OSS+contributor" alt="Typing animation of focus areas" />
  <br /><br />
  <a href="https://github.com/anushkaaa26/anushka-resume/blob/main/resume.pdf"><img src="https://img.shields.io/badge/Resume-PDF-06B6D4?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume PDF" /></a>
  <a href="https://www.linkedin.com/in/anushka-dhiman-7b306027b/"><img src="https://img.shields.io/badge/LinkedIn-Connect-8B5CF6?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://leetcode.com/u/anushkadhiman101/"><img src="https://img.shields.io/badge/LeetCode-200%2B_Solved-F59E0B?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode" /></a>
  <a href="mailto:anushkadhiman101@gmail.com"><img src="https://img.shields.io/badge/Email-Hire_Me-EC4899?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://github.com/anushkaaa26?tab=repositories"><img src="https://img.shields.io/badge/Open_Source-Upstream_PRs-10B981?style=for-the-badge&logo=github&logoColor=white" alt="Open Source" /></a>
</div>
 
<p align="center">I build AI and data systems, then test them the way they will actually be used: evals, guardrails and benchmarks before the demo.</p>
 
<div align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</div>
 
### Experience and what I offer
 
<table>
  <tr>
    <td width="50%" valign="top">
      <b>Experience and education</b><br /><br />
      <b>AI/ML Intern at Infosys Springboard</b> <i>(Nov – Dec 2025, Remote)</i><br />
      &nbsp;&nbsp;Built <b>AI-ImpactSense</b> comparing 5 classifiers on 1,300+ seismic records. Random Forest reached <b>91% test accuracy</b> (5-fold CV) in a live <a href="https://ai-impactsense-jghxyvcnxdftwkqjgr3imr.streamlit.app/">Streamlit app</a> (<a href="https://github.com/anushkaaa26/AI-ImpactSense">code</a>).<br /><br />
      <b>B.Tech CSE (AI & ML), VIT Bhopal</b> <i>(2023 – 2027)</i><br />
      &nbsp;&nbsp;200+ LeetCode problems solved.<br /><br />
      <b>Certifications:</b> NPTEL Cloud Computing (<b>IIT Kharagpur</b>), Applied ML in Python (<b>University of Michigan</b>).
    </td>
    <td width="50%" valign="top">
      <b>What I bring on day one</b><br /><br />
      <b>Production AI and safety:</b> evaluation-driven RAG, <code>sqlglot</code> AST guardrails, PII redaction, and sub-millisecond policy proxies.<br /><br />
      <b>Data and cloud pipelines:</b> serverless AWS medallion lakehouses (PySpark, Athena, Terraform), DuckDB, and <code>pgvector</code> hybrid search.<br /><br />
      <b>Upstream open source:</b> merged work in <b>SQLFluff</b>, and open PRs to <b>Hugging Face Hub</b>, <b>Langfuse</b>, <b>Dagster</b> and <b>SymPy</b>.<br /><br />
      <b>Availability:</b> open to <b>2026–2027 internships and new-grad offers</b> (remote, Gurugram, Noida, Bengaluru).
    </td>
  </tr>
</table>
 
<div align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</div>
 
### Pick a track
 
<details open>
<summary><b>AI, LLM and agent systems</b> (RAG, evals, LangGraph, guardrails)</summary>
 
| System | Engineering proof and verified benchmarks | Stack | Live and code |
| :--- | :--- | :--- | :--- |
| **PeopleOps Copilot** | Hybrid BM25 + FAISS RAG (`100%` accuracy and `0` hallucinations on 50 evals), name and gender bias audit (`100%` rank stability), `sqlglot` AST gate (`18/18` Pytest) | `Python` `LangGraph` `FastAPI` `DuckDB` `Next.js` | [Live](https://peopleops-copilot.vercel.app/) [Code](https://github.com/anushkaaa26/peopleops-copilot) |
| **TrueHire** | ATS ingestion (`38` companies, `7,278` postings), `pgvector` HNSW + GIN hybrid RRF, grounded ghost-job critic (`1.00` tool, schema and groundedness on 50 evals, `30.4 ms` p50) | `Python` `FastAPI` `pgvector` `Docker` | [Live](https://true-hire-lime.vercel.app/) [Code](https://github.com/anushkaaa26/TrueHire) |
| **SentinelSQL** | Fail-closed `sqlglot` AST Text-to-SQL firewall (`0/15` red-team bypasses). Lifted Qwen2.5-7B valid SQL from `74%` to `88%` on a 65-case financial benchmark | `Python` `sqlglot` `DuckDB` `TypeScript` | [Live](https://sentinel-sql.vercel.app/) [Code](https://github.com/anushkaaa26/sentinel-sql) |
| **Clearfit** | Hybrid ATS scorer (`50%` embeddings, `30%` hard skills, `20%` rubric) with a browser voice and text mock interviewer and Supabase auth | `Next.js` `TypeScript` `OpenAI` `Postgres` | [Live](https://clearfit-resume-analyzer.vercel.app/) [Code](https://github.com/anushkaaa26/clearfit-resume-analyzer) |
| **FINORA** | Multi-agent financial intelligence with live NSE market data, Monte Carlo risk simulation, and SEC filing RAG | `Python` `FastAPI` `Next.js` `RAG` | [Live](https://finora-frontend-kappa.vercel.app/) [Code](https://github.com/anushkaaa26/FINORA-Multi-Agent-Financial-Decision-Intelligence-Platform) |
 
</details>
 
<details>
<summary><b>Data, analytics and quant engineering</b> (lakehouse, SQL, experimentation)</summary>
 
| System | Engineering proof and verified benchmarks | Stack | Live and code |
| :--- | :--- | :--- | :--- |
| **PayPulse Lakehouse** | Terraform-provisioned AWS medallion ETL (`339,515` records, `0` duplicates, `1,580` quarantined). SCD Type 2 Parquet cut Athena scan by **94.4%** (`3.9x` faster) | `AWS Glue` `PySpark` `Athena` `Terraform` | [Live](https://paypulse-lakehouse.vercel.app/) [Code](https://github.com/anushkaaa26/paypulse-lakehouse) |
| **NorthStar Growth** | End-to-end OTT and SaaS funnel, cohort retention, and a Python A/B test workbench with an interactive KPI dashboard | `SQL` `Python` `Next.js` `Analytics` | [Live](https://northstar-growth-analytics.vercel.app/) [Code](https://github.com/anushkaaa26/growth-analytics) |
| **CausalPulse** | Geo-experimentation and synthetic control counterfactual lift estimator for non-randomized rollouts | `Python` `Causal inference` `Dashboard` | [Live](https://causal-pulse-tfvb.vercel.app/dashboard) [Code](https://github.com/anushkaaa26/causal-pulse) |
| **Quant-Lab and Aegis-MM** | Nifty 50 strategy backtester with transaction friction and Deflated Sharpe, plus an adverse-selection-aware market-making simulator | `Python` `NumPy` `Pandas` `Next.js` | [Quant-Lab](https://quant-lab-9943.vercel.app) [Aegis-MM](https://github.com/anushkaaa26/aegis-mm-yubi) |
 
</details>
 
<details>
<summary><b>Backend, platform and developer tools</b> (AST analysis, security, distributed systems)</summary>
 
| System | Engineering proof and verified benchmarks | Stack | Live and code |
| :--- | :--- | :--- | :--- |
| **ImpactLens** | Hybrid SHA-256 cached Python AST (`8.8 ms` re-index) with a `coverage.py` graph in DuckDB and diff-scoped mutation testing. Cut test selection to `11.8%` (**94.8% CI time saved**, `100%` mutant recall) | `Python` `AST` `DuckDB` `FastAPI` `Next.js` | [Live](https://impactlens-lyart-ten.vercel.app/) [Code](https://github.com/anushkaaa26/impactlens) |
| **AP2-Guard** | Zero-LLM deterministic AST-diff payment firewall that validates `CartMandate` against `IntentSpec` in **0.24 ms p99** (`100%` prompt-injection recall) for Stripe Issuing webhooks | `Python` `FastAPI` `RFC 8785` `Next.js` | [Live](https://ap2-guard.vercel.app/) [Code](https://github.com/anushkaaa26/ap2-guard) |
| **Ops-Pilot** | Incident triage and runbook automation co-pilot with structured diagnostics and audit trails | `Python` `TypeScript` `Next.js` | [Live](https://ops-pilot-sigma-seven.vercel.app/) [Code](https://github.com/anushkaaa26/Ops-Pilot) |
| **Acclime Eurotrack** | Engagement intelligence explorer with NL-to-SQL querying and a Model Context Protocol (MCP) server | `Python` `MCP` `SQL` `FastAPI` | [Live](https://acclime-eurotrack.onrender.com) [Code](https://github.com/anushkaaa26/acclime-eurotrack) |
 
</details>
 
<div align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</div>
 
### Open source contributions
 
| Project | Contribution | Status |
| :--- | :--- | :---: |
| [sqlfluff #9545](https://github.com/sqlfluff/sqlfluff/pull/9545) | Fixed the documented SQL in `Rule_Example_L001` in `sqlfluff-plugin-example`. Cleared Python 3.10–3.14, Rust dialect suites, mypy and 100% coverage CI | ![Merged](https://img.shields.io/badge/Merged-10B981?style=flat-square) |
| [huggingface_hub #5677](https://github.com/huggingface/huggingface_hub/pull/5677) | Handled `sys.stderr is None` in console-less apps across tqdm, the root logger, StatusLine and _LiveDisplay | ![Open](https://img.shields.io/badge/Open-6366F1?style=flat-square) |
| [langfuse #22604](https://github.com/langfuse/langfuse/pull/22604) | Hardened CSV exports and table copy against formula injection (CWE-1236) across 11 TypeScript, ClickHouse SQL and Next.js files | ![Open](https://img.shields.io/badge/Open-6366F1?style=flat-square) |
| [dagster #34651](https://github.com/dagster-io/dagster/pull/34651) | Normalized `..` segments and symlinks in dbt manifest artifact keys across `dagster-dg-cli` and `dagster-cloud-cli` (33/33 pytest) | ![Open](https://img.shields.io/badge/Open-6366F1?style=flat-square) |
| [sympy #32006](https://github.com/sympy/sympy/pull/32006) | Propagated sign-uncertainty `NotImplementedError` in `mrv_leadterm` and `log._eval_nseries` (262 pytest passed) | ![Open](https://img.shields.io/badge/Open-6366F1?style=flat-square) |
 
### Flagship systems
 
<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/impactlens">
        <img width="100%" src="./assets/card-impactlens.svg" alt="impactlens" />
      </a>
      <sub><a href="https://impactlens-lyart-ten.vercel.app">Live dashboard</a> and <a href="https://github.com/anushkaaa26/impactlens">source</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/peopleops-copilot">
        <img width="100%" src="./assets/card-peopleops.svg" alt="peopleops-copilot" />
      </a>
      <sub><a href="https://peopleops-copilot.vercel.app/">Live workbench</a> and <a href="https://github.com/anushkaaa26/peopleops-copilot">source</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/sentinel-sql">
        <img width="100%" src="./assets/card-sentinelsql.svg" alt="sentinel-sql" />
      </a>
      <sub><a href="https://sentinel-sql.vercel.app">Live demo</a> and <a href="https://github.com/anushkaaa26/sentinel-sql">source</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/ap2-guard">
        <img width="100%" src="./assets/card-ap2guard.svg" alt="ap2-guard" />
      </a>
      <sub><a href="https://ap2-guard.vercel.app">Live demo</a> and <a href="https://github.com/anushkaaa26/ap2-guard">source</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/Ops-Pilot">
        <img width="100%" src="./assets/card-opspilot.svg" alt="Ops-Pilot" />
      </a>
      <sub><a href="https://ops-pilot-sigma-seven.vercel.app/">Live app</a> and <a href="https://github.com/anushkaaa26/Ops-Pilot">source</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/anushkaaa26/vizexperts-inspection">
        <img width="100%" src="./assets/card-vizexperts.svg" alt="vizexperts-inspection" />
      </a>
      <sub><a href="https://github.com/anushkaaa26/vizexperts-inspection">Source</a></sub>
    </td>
  </tr>
</table>
 
<div align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</div>
 
### GitHub at a glance
 
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=anushkaaa26&show_icons=true&hide_border=true&theme=tokyonight" />
    <img alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=anushkaaa26&show_icons=true&hide_border=true" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=anushkaaa26&layout=compact&hide_border=true&theme=tokyonight" />
    <img alt="Top languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=anushkaaa26&layout=compact&hide_border=true" />
  </picture>
</p>
 
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=anushkaaa26&hide_border=true&theme=tokyonight" />
    <img alt="GitHub streak" src="https://streak-stats.demolab.com/?user=anushkaaa26&hide_border=true" />
  </picture>
</p>
 
### Contribution snake
 
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./dist/github-contribution-grid-snake-dark.svg" />
    <img alt="Animated contribution snake" src="./dist/github-contribution-grid-snake.svg" />
  </picture>
</p>
 
### Tech stack
 
<p align="center">
  <img src="https://skillicons.dev/icons?i=python,typescript,javascript,nextjs,react,fastapi,postgres,docker,aws,terraform,pytorch,pandas,numpy,scikitlearn,redis,githubactions,git,tailwind,vercel&theme=dark" alt="Tech stack icons" />
</p>
 
<p align="center">
  <img src="https://img.shields.io/badge/LangGraph-EC4899?style=flat-square" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangChain-10B981?style=flat-square" alt="LangChain" />
  <img src="https://img.shields.io/badge/sqlglot-8B5CF6?style=flat-square" alt="sqlglot" />
  <img src="https://img.shields.io/badge/DuckDB-F59E0B?style=flat-square" alt="DuckDB" />
  <img src="https://img.shields.io/badge/pgvector-3B82F6?style=flat-square" alt="pgvector" />
  <img src="https://img.shields.io/badge/PySpark-F97316?style=flat-square" alt="PySpark" />
  <img src="https://img.shields.io/badge/Dagster-6366F1?style=flat-square" alt="Dagster" />
  <img src="https://img.shields.io/badge/Langfuse-0EA5E9?style=flat-square" alt="Langfuse" />
  <img src="https://img.shields.io/badge/Streamlit-F43F5E?style=flat-square" alt="Streamlit" />
  <img src="https://img.shields.io/badge/MCP-14B8A6?style=flat-square" alt="MCP" />
  <img src="https://img.shields.io/badge/Pytest-10B981?style=flat-square" alt="Pytest" />
  <img src="https://img.shields.io/badge/Ruff-EC4899?style=flat-square" alt="Ruff" />
</p>
 
<div align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</div>
 
### Let's talk
 
<p align="center">
  <a href="mailto:anushkadhiman101@gmail.com"><img src="https://img.shields.io/badge/Email-anushkadhiman101%40gmail.com-EC4899?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://www.linkedin.com/in/anushka-dhiman-7b306027b/"><img src="https://img.shields.io/badge/LinkedIn-Anushka_Dhiman-8B5CF6?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>
 
<p align="center">
  <img src="https://komarev.com/ghpvc/?username=anushkaaa26&label=Profile+views&color=0E9AA7&style=flat-square" alt="Profile views" />
</p>
 
