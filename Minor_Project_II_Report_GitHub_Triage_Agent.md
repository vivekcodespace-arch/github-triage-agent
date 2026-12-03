AUTONOMOUS MULTI-STEP AI GITHUB TRIAGE & WORKFLOW ORCHESTRATION SYSTEM
A Minor Project-II Report Submitted in Partial Fulfillment for the Award of
Bachelor of Technology in Department of CSE-AIML
Submitted to
**RAJIV GANDHI PROUDYOGIKI VISHWAVIDYALAYA**
**BHOPAL (M.P.)**

> **[FIGURE 0.1: LNCT Bhopal Institutional Emblem / University Crest]** (2.0" × 2.0") — Official circular emblem of Lakshmi Narain College of Technology (LNCT), Bhopal and/or RGPV crest rendered in high resolution centered on the title page.

MINOR PROJECT-II REPORT
Submitted by
**VIVEK SHARMA [0103AL231230]**
*[Co-Author Name(s) & Roll Number(s), if applicable]*
Under the supervision of
**[Guide Name & Designation]**
Department of CSE-AIML, Lakshmi Narain College
of Technology, Bhopal (M.P.)
Session
2026–27

---

LAKSHMI NARAIN COLLEGE OF TECHNOLOGY, BHOPAL
Department of CSE-AIML

> **[FIGURE 0.2: LNCT Department Header Emblem]** (1.5" × 1.5") — Official circular seal of Lakshmi Narain College of Technology, Bhopal centered directly above the CERTIFICATE heading.

CERTIFICATE
This is to certify that the work embodied in this project work entitled **"Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System"** has been satisfactorily completed by **Vivek Sharma (0103AL231230)** *[and Co-Author Name(s) & Roll Number(s), if applicable]*. It is a bonafide piece of work, carried out under our guidance in the **Department of CSE-AIML, Lakshmi Narain College of Technology, Bhopal** for the partial fulfillment of the award of **Bachelor of Technology** during the academic year **2026–2027**.

---

LAKSHMI NARAIN COLLEGE OF TECHNOLOGY, BHOPAL
Department of CSE-AIML
ACKNOWLEDGEMENT
We express our deep sense of gratitude to **[Guide Name & Designation]**, Department of CSE-AIML, Lakshmi Narain College of Technology, Bhopal, whose valuable guidance, constructive feedback, and timely encouragement enabled us to conceptualize, architect, and successfully complete this project work.
A special note of thanks goes to **Dr. Tripti Saxena (Professor & Head, Department of CSE-AIML)** for her continuous support, academic leadership, and insightful suggestions, which helped refine the technical direction and execution of this project.
We would also like to extend our sincere gratitude to the management of Lakshmi Narain College of Technology, Bhopal, and all faculty and staff members of the Department of CSE-AIML, whose constant encouragement and technical assistance made this project a successful and enriching learning experience.

---

INDEX
| S.NO | TOPICS | PAGES |
| --- | --- | --- |
| **1.** | **Problem Domain Description** (Introduction, Applications, Challenges, Problem Statement) | Auto |
| **2.** | **Literature Survey** (Evolution, Existing Systems, Comparative Analysis, Research Gaps) | Auto |
| **3.** | **Major Objective & Scope of the Project** (Objectives, In-Scope, Out-of-Scope, Constraints) | Auto |
| **4.** | **Problem Analysis and Requirement Specification** (FR1–FR8, NFR1–NFR7, Risk Matrix) | Auto |
| **5.** | **Detailed Design (Modeling, ERD, DFD, UML)** (Architecture, DFD 0/1, ERD, UML, Modules) | Auto |
| **6.** | **Hardware and Software Platform Environment** (Hardware, Stack, Suitability Analysis) | Auto |
| **7.** | **Snapshots of Input & Output** (10-Stage Execution Walkthroughs & Telemetry Evidence) | Auto |
| **8.** | **Coding** (Modular Implementation of `api.py`, `src/`, `scripts/`, `static/index.html`) | Auto |
| **9.** | **Project Limitations and Future Scope** (Current Boundaries & Roadmap Enhancements) | Auto |
| **10.** | **References** (Research Papers, Official SDK Docs, Project Repository) | Auto |


---

CHAPTER 1: PROBLEM DOMAIN DESCRIPTION

# CHAPTER 1: PROBLEM DOMAIN DESCRIPTION

1.1 Introduction

## 1.1 Introduction

Modern software development relies heavily on distributed version control and collaborative issue-tracking platforms such as GitHub. Whether in large-scale open-source ecosystems or enterprise engineering teams, issue trackers serve as the primary communication bridge between end users, QA engineers, contributors, and repository maintainers. Every day, active repositories receive dozens or hundreds of new bug reports, feature requests, documentation gaps, and configuration questions. Before any code fix or architectural change can begin, maintainers must manually perform **issue triage**—the process of reading incoming reports, verifying whether key diagnostic information is present, cross-referencing existing repository labels, assigning accurate taxonomy tags, and posting an initial acknowledgment or clarification request.
Historically, issue triage was treated as a purely human editorial task or delegated to rigid, rule-based automation scripts. Simple keyword matchers and regular-expression bots could apply a `bug` label if a user checked a form box, yet they failed completely when users submitted free-form descriptions, mixed multiple topics into a single thread, or omitted critical reproduction steps. Classical supervised machine learning classifiers improved upon static rules by learning term-frequency patterns from historical issue corpora, but they still lacked semantic reasoning and could neither adapt dynamically to newly created repository labels nor compose contextual, empathetic responses tailored to the exact missing details in a report.
The emergence of Large Language Models (LLMs) equipped with **structured function calling (tool use)** has fundamentally transformed this problem domain. Rather than generating isolated text completions, modern AI agents operate within an iterative **sense–reason–act loop** (commonly formalized as the ReAct paradigm). An autonomous triage agent can inspect a live GitHub issue via REST APIs, query the target repository's actual label catalog at runtime, reason semantically over the issue title and body, select only valid non-duplicate labels, apply them programmatically, and draft a concise, context-aware comment requesting missing environment or reproduction details.
However, transitioning an LLM-powered triage prototype from a fragile script into a dependable engineering system introduces critical operational requirements. Unconstrained agent loops can enter infinite retry cycles or exhaust API quotas; repeated evaluation runs against identical prompts incur unnecessary cloud inference fees; and command-line-only execution hides real-time reasoning steps from maintainers. Therefore, this project designs and implements an **Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System**—combining a bounded Groq LLM tool-calling engine, PyGithub REST integration, deterministic SHA-256 disk caching, granular token and USD cost accounting, structured JSON execution telemetry, and a real-time FastAPI + Server-Sent Events (SSE) web interface.
1.2 Real-World Applications

## 1.2 Real-World Applications

Automated multi-step issue triage and workflow orchestration addresses acute operational bottlenecks across software engineering, DevOps, and developer-relations ecosystems:
a. Open-Source Repository Maintenance

### a. Open-Source Repository Maintenance

Popular open-source repositories often face severe maintainer burnout due to a high ratio of incoming community issues to core maintainers. An autonomous triage system immediately acknowledges newly filed issues, applies repository-specific labels (`bug`, `enhancement`, `documentation`, `question`, `help wanted`), and politely prompts contributors for missing stack traces or version numbers before a human maintainer opens the thread.
b. Enterprise DevOps & Internal Developer Platforms (IDPs)

### b. Enterprise DevOps & Internal Developer Platforms (IDPs)

Large software organizations manage hundreds of internal microservices and platform repositories. Integrating an agentic triage layer streamlines ticket routing across engineering squads, enforces consistent taxonomy hygiene for sprint planning, and reduces Mean Time to Triage (MTTT) across internal issue backlogs.
c. Automated Bug Report Quality Assurance

### c. Automated Bug Report Quality Assurance

A major cause of delayed bug resolution is incomplete reporting—users frequently submit vague titles without reproduction steps, operating system details, or package versions. By analyzing issue bodies semantically, the agent detects missing diagnostic prerequisites and posts targeted clarification requests, ensuring engineering teams receive actionable bug reports.
d. Developer Support & Community Management

### d. Developer Support & Community Management

Developer-facing SDKs, APIs, and frameworks receive a mixture of genuine defects and usage questions. Automated semantic classification separates `question` or `documentation` requests from critical `bug` reports, enabling community managers and technical writers to prioritize documentation improvements.
e. Agile Backlog Grooming & Sprint Prioritization

### e. Agile Backlog Grooming & Sprint Prioritization

Accurate, consistent labeling is a prerequisite for automated project boards, release-note generators, and backlog dashboards. By enforcing label selection strictly against live repository metadata, the orchestration system keeps GitHub Projects boards synchronized without manual tagging overhead.
f. Audit-Ready AI Cost & Telemetry Governance

### f. Audit-Ready AI Cost & Telemetry Governance

Engineering leaders deploying LLM automation require strict visibility into token consumption, API latency, tool-invocation sequences, and per-run expenditure. Structured `AgentRun` JSON logs and deterministic caching make the system suitable for cost-governed pilot deployments and reproducible evaluation benchmarks.
g. Academic & Sandbox Software Engineering Labs

### g. Academic & Sandbox Software Engineering Labs

In university and corporate training environments, students and junior engineers learn API orchestration, prompt engineering, and deterministic evaluation through controlled sandbox repositories, observing live tool-calling traces through a clean web dashboard.
1.3 Domain Challenges

## 1.3 Domain Challenges

Building a production-grade autonomous GitHub triage agent involves overcoming several non-trivial technical and operational challenges:
- **Variations in Unstructured Natural Language Input:** Real-world GitHub issues vary drastically in tone, formatting, and completeness, containing code snippets, error logs, or terse one-line complaints that defeat brittle keyword rules.
- **Hallucination of Non-Existent Labels & Invalid Tool Arguments:** Without strict grounding, language models frequently invent plausible labels absent from the target repository, causing GitHub REST API 422/404 errors or duplicate labels.
- **Multi-Step Orchestration & Infinite Loop Risk:** An agent must invoke tools in logical dependency order (inspect issue and labels before mutating state) while preventing runaway retries when an API returns an error.
- **External API Latency & Rate Limiting:** Every triage workflow depends on two distinct cloud endpoints (Groq inference and GitHub REST API), requiring graceful error handling and low-latency orchestration.
- **Inference Cost & Non-Reproducible Development Testing:** Repeatedly invoking cloud LLMs during prompt tuning consumes credits and introduces stochastic drift unless mitigated by deterministic disk caching.
- **Lack of Real-Time Observability in CLI-Only Workflows:** Traditional terminal scripts hide intermediate reasoning steps from web users unless streamed non-blockingly over SSE.
- **Credential Security & Safe Mutation Boundaries:** Server-side isolation of `GITHUB_TOKEN` and `GROQ_API_KEY` is mandatory to prevent accidental secret exposure.
1.4 Problem Statement

## 1.4 Problem Statement

Despite the ubiquity of GitHub as a collaborative engineering platform, manual issue triage remains slow, repetitive, and inconsistent, while legacy rule-based bots and static classifiers lack the semantic reasoning required to inspect incomplete reports, adapt dynamically to repository label schemas, and draft helpful developer responses. Therefore, the formal problem addressed in this project is:

> “To design and develop an Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System that leverages a bounded LLM tool-calling loop, live GitHub REST API integration, deterministic SHA-256 disk caching, per-run token and USD cost telemetry, and a FastAPI Server-Sent Events (SSE) web interface to accurately analyze, label, and respond to GitHub issues in real time.”

Specifically, the solution delivers:
- **Live Issue & Metadata Grounding:** Programmatic retrieval of full issue context (`get_issue`) and dynamic repository label enumeration (`list_available_labels`) prior to mutation.
- **Controlled Multi-Step Execution:** A bounded `TriageAgent` loop (`max_iterations = 6`) with structured JSON schemas and resilient error recovery.
- **Idempotent & Polite State Mutation:** Attachment of 1 to 3 verified non-duplicate labels (`add_labels_to_issue`) and concise Markdown acknowledgment/clarification comments (`post_comment`).
- **Deterministic Caching & Cost Observability:** SHA-256 disk caching (`cache/llm/`), per-model USD cost tracking (`pricing.py`), and persistent `AgentRun` JSON logs (`logs/runs/`).
- **Real-Time Web Orchestration:** Line-by-line subprocess streaming over FastAPI SSE (`/api/triage`) to an interactive browser dashboard.

---

CHAPTER 2: LITERATURE SURVEY

# CHAPTER 2: LITERATURE SURVEY

2.1 Introduction

## 2.1 Introduction

Automated issue triage has been an active research area in empirical software engineering and Mining Software Repositories (MSR) for over two decades. Early studies focused on reducing bug-assignment delays in large open-source ecosystems such as Eclipse, Mozilla, and Apache by applying statistical text classification to bug titles and descriptions. As software workflows migrated onto cloud-hosted platforms like GitHub, automation expanded beyond developer assignment to encompass automated labeling, duplicate detection, template enforcement, and interactive bot responses. With the maturation of Large Language Models (LLMs) and structured function calling, triage has evolved from passive classification into autonomous **agentic workflow orchestration**.
2.2 Early & Rule-Based Approaches to Issue Triage

## 2.2 Early & Rule-Based Approaches to Issue Triage

2.2.1 Keyword Matching & Regular Expression Bots (2010s–Present)

### 2.2.1 Keyword Matching & Regular Expression Bots (2010s–Present)

Early GitHub triage tools relied on deterministic rule engines and regular expressions (e.g., GitHub Actions labelers and static YAML configuration bots), applying tags whenever titles or bodies matched predefined substrings.
- **Advantages:** Zero inference cost, millisecond execution, and completely deterministic behavior.
- **Limitations:** Brittle semantic comprehension when reporters omit expected keywords, high rule-maintenance overhead, and inability to draft contextual clarification requests.
2.2.2 Heuristic & Template-Driven Issue Forms

### 2.2.2 Heuristic & Template-Driven Issue Forms

YAML Issue Forms standardize submissions via dropdowns and required fields, yet users routinely bypass templates, paste unstructured logs into single fields, or select inaccurate categories, leaving maintainers with manual verification work.
2.3 Classical Machine Learning & NLP Approaches

## 2.3 Classical Machine Learning & NLP Approaches

2.3.1 TF-IDF with Support Vector Machines (SVM) & Naive Bayes

### 2.3.1 TF-IDF with Support Vector Machines (SVM) & Naive Bayes

Seminal research by Čubranić and Murphy (2004) and Anvik et al. (2006) framed bug triage as supervised text classification using TF-IDF feature vectors paired with Naive Bayes or SVM models.
- **Strengths:** Learns repository vocabulary from historical trackers without hand-crafted regex rules and executes quickly on CPU hardware.
- **Limitations:** Requires hundreds of labeled historical issues per repository (cold-start failure), cannot adapt to newly added labels without retraining, and cannot generate natural-language responses.
2.3.2 Topic Modeling (LDA) & Early Neural Word Embeddings

### 2.3.2 Topic Modeling (LDA) & Early Neural Word Embeddings

Subsequent approaches incorporated Latent Dirichlet Allocation (LDA), Word2Vec, and shallow CNN/LSTM architectures to capture semantic similarity across synonymous reports, yet remained restricted to static label taxonomies without live API interaction.
2.4 Modern LLM & Agentic Tool-Calling Approaches

## 2.4 Modern LLM & Agentic Tool-Calling Approaches

2.4.1 Zero-Shot Prompting & Single-Turn LLM Classification

### 2.4.1 Zero-Shot Prompting & Single-Turn LLM Classification

Instruction-tuned LLMs enabled zero-shot issue categorization without historical training sets. However, single-turn prompting treats the model as an isolated text generator, forcing external glue code to parse brittle prose outputs and handle API mutations manually.
2.4.2 ReAct & Structured Function-Calling Agent Architectures

### 2.4.2 ReAct & Structured Function-Calling Agent Architectures

Yao et al. (2022) introduced **ReAct (Reasoning + Acting)**, demonstrating that interleaving reasoning steps with external tool calls reduces hallucination and grounds decisions in live observations. Modern inference APIs formalize this via **structured JSON Schema function calling**, enabling an agent to call `get_issue`, `list_available_labels`, `add_labels_to_issue`, and `post_comment` safely in sequence.
2.4.3 High-Throughput Inference Engines (Groq LPU & Open-Weight Models)

### 2.4.3 High-Throughput Inference Engines (Groq LPU & Open-Weight Models)

Multi-turn agent loops multiply round-trip latency on conventional GPU endpoints. Groq's Language Processing Unit (LPU) executes open-weight models (`openai/gpt-oss-20b`, `openai/gpt-oss-120b`, `qwen/qwen3.8-27b`) at ultra-low latency, making multi-step interactive streaming practical.
2.4.4 Deterministic Caching & Cost-Aware Agentic Pipelines

### 2.4.4 Deterministic Caching & Cost-Aware Agentic Pipelines

Because every agent turn resends prior conversation history and tool schemas, **content-addressed SHA-256 disk caching** and **per-model USD pricing telemetry** have emerged as vital engineering patterns for reproducible evaluation and cost control.
2.5 Review of Existing Systems & Frameworks

## 2.5 Review of Existing Systems & Frameworks

2.5.1 GitHub Native Automation (GitHub Actions & Probot)

### 2.5.1 GitHub Native Automation (GitHub Actions & Probot)

Event-driven serverless workflows triggered by webhooks excel at static CI checks and rule-based labeling, but lack built-in multi-step LLM tool loops, local SSE inspection dashboards, and deterministic disk caching.
2.5.2 Heavyweight Multi-Agent Frameworks (LangChain, AutoGen, CrewAI)

### 2.5.2 Heavyweight Multi-Agent Frameworks (LangChain, AutoGen, CrewAI)

General-purpose orchestration frameworks provide rapid cross-provider abstractions, yet deep wrapper hierarchies obscure raw prompts, tool payloads, and exact token accounting while introducing dependency bloat for focused REST workflows.
2.5.3 Lightweight Direct-API Tool-Calling Agents (Proposed Architecture)

### 2.5.3 Lightweight Direct-API Tool-Calling Agents (Proposed Architecture)

Building directly atop official SDKs (`groq`, `PyGithub`, `fastapi`) with explicit JSON schemas, typed dataclasses, SHA-256 disk caching, and SSE streaming yields maximum transparency, deterministic testing, and zero framework lock-in.
2.6 Comparative Analysis of Existing Techniques

## 2.6 Comparative Analysis of Existing Techniques

| Technique / Approach | Semantic Accuracy | Execution Latency | Dynamic Grounding | Cost & Cache Control | Complexity |
| --- | --- | --- | --- | --- | --- |
| Regex / Rule-Based Bots | Low | Very Low (ms) | No (Static YAML) | N/A (Free) | Low |
| TF-IDF + SVM / Naive Bayes | Medium | Low | No (Fixed Classes) | N/A (Local CPU) | Medium |
| Single-Turn Zero-Shot LLM | High | Medium | Partial (Manual) | Low | Low |
| Heavy Frameworks (LangChain/CrewAI) | High | Medium–High | Yes | Low (Opaque) | High |
| GitHub Actions + Basic AI Script | Medium–High | Medium | Partial | Low | Medium |
| **Proposed Direct Tool-Calling Agent (Groq + FastAPI + SHA-256 Cache)** | **Very High** | **Low (LPU + Cache)** | **Yes (Live API)** | **High (SHA-256 + USD Tracker)** | **Medium (Modular)** |

From Table 2.1, a direct-API structured tool-calling architecture powered by Groq inference provides the optimal balance between semantic reasoning depth, dynamic repository grounding, execution transparency, and deterministic cost control.
2.7 Research Gaps Identified

## 2.7 Research Gaps Identified

- **Framework Abstraction Bloat vs. Engineering Transparency:** Heavy frameworks conceal prompt payloads and token consumption behind opaque layers.
- **Absence of Deterministic LLM Caching:** Repeated evaluations without content-addressed disk caching waste API credits and produce non-deterministic test behavior.
- **Lack of Integrated Token & Financial Cost Telemetry:** Most triage bots omit per-run prompt/completion token tracking and USD expenditure estimation.
- **Unconstrained Label Hallucination:** Single-turn prompts invent labels absent from the repository unless grounded via mandatory `list_available_labels` inspection.
- **Opaque CLI-Only Execution:** Batch scripts lack live browser streaming for collaborative monitoring and instant run cancellation.
2.8 Summary of Findings & 2.9 Conclusion

## 2.8 Summary of Findings & 2.9 Conclusion

The literature survey demonstrates a decisive shift from brittle regex matchers and dataset-bound classical classifiers toward ReAct-style tool-augmented LLM agents. By pairing direct Groq function calling and PyGithub REST tools with SHA-256 disk caching, USD cost telemetry, and FastAPI SSE streaming, this project directly resolves the identified gaps. Chapter 3 formalizes these findings into concrete project objectives and scope boundaries.

---

CHAPTER 3: MAJOR OBJECTIVE & SCOPE OF THE PROJECT

# CHAPTER 3: MAJOR OBJECTIVE & SCOPE OF THE PROJECT

3.1 Introduction

## 3.1 Introduction

Clearly defined objectives and well-bounded project scope translate architectural insights into an implementable, verifiable software system. This chapter establishes the seven core engineering objectives of the **Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System**, defines explicit In-Scope and Out-of-Scope boundaries for the current release, and outlines real-world operational constraints.
3.2 Major Objectives of the Project

## 3.2 Major Objectives of the Project

3.2.1 Objective 1: Autonomous Multi-Step Issue Inspection & Context Gathering

### 3.2.1 Objective 1: Autonomous Multi-Step Issue Inspection & Context Gathering

To retrieve full issue metadata (`title`, `body`, `author`, `current_labels`, `state`, `url`) securely via `get_issue` using `GITHUB_TOKEN`, ensuring the agent inspects complete context once per run prior to decision-making.
3.2.2 Objective 2: Dynamic Repository-Grounded Label Classification

### 3.2.2 Objective 2: Dynamic Repository-Grounded Label Classification

To eliminate label hallucinations by calling `list_available_labels` at runtime, selecting 1 to 3 contextually appropriate labels absent from the issue's existing tags, and applying them via `add_labels_to_issue`.
3.2.3 Objective 3: Context-Aware, Actionable Developer Response Drafting

### 3.2.3 Objective 3: Context-Aware, Actionable Developer Response Drafting

To post concise, polite, Markdown-formatted acknowledgment comments via `post_comment`, detecting missing diagnostic prerequisites (reproduction steps, software version, runtime environment) and requesting those details without generic signatures.
3.2.4 Objective 4: Bounded & Fault-Tolerant Tool-Calling Loop

### 3.2.4 Objective 4: Bounded & Fault-Tolerant Tool-Calling Loop

To orchestrate reasoning inside `TriageAgent` capped at `DEFAULT_MAX_ITERATIONS = 6`, safely catching JSON parsing errors or `GithubException` failures as structured error dictionaries so the model can adjust rather than crash.
3.2.5 Objective 5: Deterministic SHA-256 Disk Caching for Cost-Free Reproducibility

### 3.2.5 Objective 5: Deterministic SHA-256 Disk Caching for Cost-Free Reproducibility

To compute deterministic 16-character SHA-256 keys over `{model, messages, tools}` and cache raw responses in `cache/llm/` when `USE_LLM_CACHE=true`, enabling instant offline replay and zero-cost debugging while supporting `USE_LLM_CACHE=false` for live evaluations.
3.2.6 Objective 6: Granular Token Accounting & USD Cost Telemetry

### 3.2.6 Objective 6: Granular Token Accounting & USD Cost Telemetry

To accumulate `input_tokens` and `output_tokens` across every reasoning turn, compute estimated USD expenditure via `src/pricing.py`, and persist complete `AgentRun` JSON traces into `logs/runs/`.
3.2.7 Objective 7: Real-Time Web Interface via FastAPI & Server-Sent Events (SSE)

### 3.2.7 Objective 7: Real-Time Web Interface via FastAPI & Server-Sent Events (SSE)

To deliver a responsive single-page web UI (`static/index.html`) backed by FastAPI (`api.py`) that spawns `scripts/triage.py` asynchronously, streams stdout line-by-line over `/api/triage`, supports instant cancellation, and renders post-run summary cards.
3.3 Scope of the Project

## 3.3 Scope of the Project

3.3.1 In-Scope Functionalities

### 3.3.1 In-Scope Functionalities

- **Live GitHub Issue Retrieval & Label Enumeration:** Secure PyGithub integration reading issue content and dynamic repository label catalogs.
- **Automated Labeling & Comment Posting:** Idempotent addition of 1–3 valid labels and publication of tailored Markdown responses.
- **Bounded Multi-Step Agentic Orchestration:** Groq Chat Completions loop (`DEFAULT_MODEL = "openai/gpt-oss-20b"`) with structured JSON schemas and side-effect tracking.
- **Deterministic Disk Caching & Cost Estimation:** SHA-256 disk caching (`src/llm_cache.py`) and USD cost calculation (`src/pricing.py`).
- **Dual Execution Modes & Audit Persistence:** Both CLI runner (`scripts/triage.py`) and FastAPI SSE web UI (`api.py` + `static/index.html`) saving logs to `logs/runs/`.
- **Automated Integration Testing:** `pytest`-based verification suites (`tests/test_github_tools.py`, `tests/test_agent.py`) targeting a configurable `SANDBOX_REPO`.
3.3.2 Out-of-Scope Functionalities (Current Version)

### 3.3.2 Out-of-Scope Functionalities (Current Version)

- **Autonomous Source Code Patching or Pull Request Creation:** The agent triages issues and drafts responses; it does not modify source files or submit commits.
- **Unattended Production Webhook Listener:** Triage runs are initiated on demand via Web UI or CLI rather than listening continuously to public GitHub webhook events.
- **Multi-Tenant OAuth SaaS Hosting & RBAC:** Operates as a single-operator local workstation tool using server-side `.env` credentials.
- **Cross-Issue Semantic Vector Search:** Does not maintain an external vector database for automated duplicate-issue linking across historical archives.
- **Non-GitHub Issue Trackers:** Scoped exclusively to GitHub REST APIs via PyGithub (Jira, Linear, and GitLab are excluded).
3.3.3 Real-World Boundaries and Constraints

### 3.3.3 Real-World Boundaries and Constraints

- **Network & API Constraints:** Uncached triage runs require outbound HTTPS connectivity to `api.github.com` and `api.groq.com` plus valid token quotas.
- **Model & Metadata Constraints:** Classification accuracy depends on LLM reasoning quality and clear repository label descriptions.
- **Execution Ceiling:** Agent turns are strictly capped at `max_iterations = 6` to guarantee termination and predictable cost bounds.
3.4 Importance of Setting Objectives and Scope

## 3.4 Importance of Setting Objectives and Scope

Establishing unambiguous objectives and scope prevents feature creep, isolates module responsibilities cleanly (`api.py`, `src/`, `scripts/`, `static/`), defines objective verification criteria, and protects target repositories from unintended mutations during testing.
3.5 Conclusion

## 3.5 Conclusion

This chapter defined the seven primary objectives, functional boundaries, and operational constraints of the system. Chapter 4 translates these objectives into detailed problem decomposition, `FR1–FR8` / `NFR1–NFR7` specifications, and a formal risk analysis matrix.

---

CHAPTER 4: PROBLEM ANALYSIS AND REQUIREMENT SPECIFICATION

# CHAPTER 4: PROBLEM ANALYSIS AND REQUIREMENT SPECIFICATION

4.1 Introduction

## 4.1 Introduction

A rigorous problem analysis and formal requirement specification translate project objectives into verifiable engineering contracts prior to detailed architectural modeling. This chapter decomposes the GitHub triage orchestration problem, outlines the six-layer system architecture, defines Functional Requirements (`FR1–FR8`) and Non-Functional Requirements (`NFR1–NFR7`), formalizes mathematical caching and cost models, specifies input/output contracts, and documents technical risk mitigations.
4.2 Problem Analysis

## 4.2 Problem Analysis

4.2.1 Problem Breakdown

### 4.2.1 Problem Breakdown

- **a. Autonomous Issue Inspection & Semantic Understanding:** Retrieve complete issue metadata (`title`, `body`, `author`, `current_labels`, `state`, `url`) and infer intent plus missing diagnostic details.
- **b. Dynamic Repository Label Grounding & Idempotent Mutation:** Query live repository labels at runtime, filter out already-applied tags, and attach 1 to 3 verified labels without overwriting existing metadata.
- **c. Bounded Multi-Step Reasoning & Fault-Tolerant Tool Execution:** Cap loop iterations strictly (`max_iterations = 6`), trap invalid JSON or PyGithub exceptions as structured error dictionaries, and always return a valid `AgentRun`.
- **d. Cost Governance, Reproducibility, & Real-Time Observability:** Pair SHA-256 disk caching and per-model USD pricing telemetry with non-blocking SSE browser streaming.
4.3 System Architecture Overview

## 4.3 System Architecture Overview

The system is structured across six decoupled layers:
- **1. Web Presentation Layer (`static/index.html`):** Single-page HTML5/CSS3/Vanilla JS UI featuring multi-format input parsing, `EventSource` streaming, status pill, timer, Stop button, and summary cards.
- **2. API & Async Streaming Layer (`api.py`):** FastAPI + Uvicorn server exposing `/`, `/api/defaults`, and `/api/triage`, spawning `scripts/triage.py` asynchronously and framing SSE events.
- **3. CLI Runner & Audit Persistence Layer (`scripts/triage.py`):** Parses `--repo` and `--issue`, invokes `triage_issue()`, prints structured summaries, and saves JSON logs to `logs/runs/`.
- **4. Core Agentic Orchestration Layer (`src/agent.py`, `src/agent_run.py`, `src/tool_schemas.py`):** Hosts `TriageAgent`, `SYSTEM_INSTRUCTION`, JSON Schema `TOOLS`, `TOOL_REGISTRY`, and telemetry dataclasses.
- **5. Caching & Cost Telemetry Layer (`src/llm_cache.py`, `src/pricing.py`):** Performs SHA-256 disk caching (`cache/llm/`) and calculates model-specific USD cost.
- **6. External GitHub Integration Layer (`src/github_tools.py`):** Wraps PyGithub in a lazy singleton client exposing primitive-typed tool functions.
4.4 Functional Requirements

## 4.4 Functional Requirements

4.4.1 FR1: Multi-Format Target Resolution & Defaults Discovery

### 4.4.1 FR1: Multi-Format Target Resolution & Defaults Discovery

The UI shall parse `owner/repo#number`, `#number` / `number` (backed by `/api/defaults` `SANDBOX_REPO`), and full GitHub issue URLs; `scripts/triage.py` shall accept `--repo` and `--issue` CLI arguments.
4.4.2 FR2: GitHub Issue Context Retrieval

### 4.4.2 FR2: GitHub Issue Context Retrieval

`get_issue(repo, issue_number)` shall return `number`, `title`, `body`, `author`, `current_labels`, `state`, and `url`, or a structured `{"error": ...}` dictionary on failure.
4.4.3 FR3: Live Repository Label Enumeration

### 4.4.3 FR3: Live Repository Label Enumeration

`list_available_labels(repo)` shall retrieve all repository labels (`name`, `description`, `color`) prior to any labeling action.
4.4.4 FR4: Bounded Multi-Step LLM Tool-Calling Loop

### 4.4.4 FR4: Bounded Multi-Step LLM Tool-Calling Loop

`TriageAgent.triage()` shall execute Groq Chat Completions (`tool_choice="auto"`) up to `DEFAULT_MAX_ITERATIONS = 6`, accumulating tokens, dispatching tools via `TOOL_REGISTRY`, and terminating cleanly when no `tool_calls` remain.
4.4.5 FR5: Idempotent Label Application

### 4.4.5 FR5: Idempotent Label Application

`add_labels_to_issue()` shall apply 1 to 3 verified non-duplicate labels while preserving existing labels and updating `AgentRun.labels_applied`.
4.4.6 FR6: Context-Aware Comment Drafting & Posting

### 4.4.6 FR6: Context-Aware Comment Drafting & Posting

`post_comment()` shall publish a concise Markdown acknowledgment/clarification comment and set `AgentRun.comment_posted = True`.
4.4.7 FR7: Deterministic Disk Caching, Cost Estimation, & Run Persistence

### 4.4.7 FR7: Deterministic Disk Caching, Cost Estimation, & Run Persistence

`cached_call()` shall serve/store SHA-256 keyed responses under `cache/llm/` when `USE_LLM_CACHE=true`; `estimate_cost()` shall compute USD cost; `triage.py` shall write `logs/runs/<timestamp>_<issue>.json`.
4.4.8 FR8: Real-Time SSE Streaming & Cancellation

### 4.4.8 FR8: Real-Time SSE Streaming & Cancellation

`GET /api/triage` shall emit SSE `log`, `error_event`, and `done` events and terminate the worker subprocess immediately on `asyncio.CancelledError`.
4.5 Non-Functional Requirements

## 4.5 Non-Functional Requirements

- **NFR1 (Performance & Streaming):** Unbuffered `python -u` execution with `X-Accel-Buffering: no` delivers immediate line updates; disk cache hits resolve in under 10 ms.
- **NFR2 (Determinism):** Identical payloads under `USE_LLM_CACHE=true` return bit-identical responses for reproducible regression testing.
- **NFR3 (Usability & Visibility):** Zero-build Vanilla JS UI classifies log severity visually and displays seven post-run telemetry cards.
- **NFR4 (Modularity):** New GitHub tools require only adding a function in `github_tools.py` and schema entry in `tool_schemas.py`.
- **NFR5 (Reliability):** Structured try/except guards prevent unhandled crashes across JSON decoding, PyGithub, and Groq SDK calls.
- **NFR6 (Portability):** Cross-platform Python 3.10+ (`pathlib`, `asyncio`, `sys.executable`) executes on Linux, Windows, and macOS.
- **NFR7 (Security):** API keys (`GROQ_API_KEY`, `GITHUB_TOKEN`) stay strictly server-side via `.env` and are never exposed to clients.
4.6 System Models and Process Flow

## 4.6 System Models and Process Flow

4.6.1 Textual Process Flow

### 4.6.1 Textual Process Flow

1. User submits target repo/issue in UI or CLI -> 2. `api.py` spawns `scripts/triage.py` -> 3. `TriageAgent` initializes `AgentRun` and prompt history -> 4. Loop (`1..6`) checks SHA-256 cache / calls Groq -> 5. Dispatches requested tools (`get_issue`, `list_available_labels`, `add_labels_to_issue`, `post_comment`) and appends tool results -> 6. Computes USD cost and writes `logs/runs/*.json` -> 7. `api.py` emits SSE `done` with parsed summary -> 8. Browser renders summary cards.
4.6.2 Caching & Cost Estimation Models

### 4.6.2 Caching & Cost Estimation Models

- **SHA-256 Cache Key:** `K = sha256(json.dumps(payload, sort_keys=True))[:16]`, persisted at `cache/llm/{K}.json`.
- **Token Cost Formula:** `Cost_USD = (input_tokens / 1_000_000) * in_rate + (output_tokens / 1_000_000) * out_rate` using `PRICING` in `src/pricing.py`.
4.7 Input and Output Specification

## 4.7 Input and Output Specification

- **Inputs:** Repository (`owner/name`), integer `issue_number >= 1`, `.env` credentials (`GROQ_API_KEY`, `GITHUB_TOKEN`, `SANDBOX_REPO`, `USE_LLM_CACHE`), and external GitHub/Groq JSON payloads.
- **Outputs:** Applied GitHub labels, published Markdown issue comment, real-time SSE `log`/`error_event`/`done` frames, and persistent `AgentRun` JSON audit files in `logs/runs/`.
4.8 Risk Analysis Table

## 4.8 Risk Analysis Table

| Risk ID & Category | Description | Likelihood | Impact | Mitigation Strategy |
| --- | --- | --- | --- | --- |
| **R1: Label Hallucination** | LLM invents tags absent from target repo, causing 422 API errors. | Medium | High | Mandate `list_available_labels` in `SYSTEM_INSTRUCTION` and feed errors back for recovery. |
| **R2: Unbounded Loop** | Repeated tool retries exhaust API tokens and time. | Low | High | Enforce `max_iterations = 6` hard cap in `TriageAgent`. |
| **R3: Credential Leak** | Exposure of `GITHUB_TOKEN` or `GROQ_API_KEY` in UI or git. | Low | Critical | Load `.env` server-side only via `python-dotenv` and exclude in `.gitignore`. |
| **R4: Stale Cache Evals** | Live model evaluations read old responses from `cache/llm/`. | Medium | Medium | Toggle `USE_LLM_CACHE=false` in `.env` during live benchmarks. |
| **R5: Orphan Subprocess** | User aborts UI while `triage.py` keeps running. | Medium | Medium | Catch `asyncio.CancelledError` in `api.py` and call `proc.terminate()`. |
| **R6: Pricing Drift** | Provider updates token rates, skewing cost estimates. | Medium | Low | Centralize rates in `src/pricing.py` and log warnings for unlisted models. |

4.9 Summary

## 4.9 Summary

This chapter translated project goals into structured functional (`FR1–FR8`) and non-functional (`NFR1–NFR7`) contracts, formal caching/cost equations, and risk mitigations. Chapter 5 details the architectural, DFD, ERD, and UML blueprints implementing these requirements.

---

CHAPTER 5: DETAILED DESIGN (MODELING, ERD, DFD, UML)

# CHAPTER 5: DETAILED DESIGN (MODELING, ERD, DFD, UML)

5.1 Introduction

## 5.1 Introduction

Detailed design establishes the structural and behavioral blueprint of the system prior to implementation. This chapter presents the six-layer System Architecture Diagram, Data Flow Diagrams (DFD Level 0 and Level 1), Entity–Relationship & State Schema (ERD), UML Use Case, Activity, and Sequence Diagrams, and module-by-module interface specifications.
5.2 System Architecture Diagram

## 5.2 System Architecture Diagram

Figure 5.1: System Architecture of the Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System

> **[FIGURE 5.1: System Architecture of the Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System]** (6.0" × 3.5") — Six-tier layered block diagram flowing top-to-bottom: (1) Presentation Layer (static/index.html Input Bar, EventSource, Terminal, Summary Cards); (2) API & Streaming Layer (api.py FastAPI + Uvicorn + asyncio subprocess manager); (3) CLI & Audit Layer (scripts/triage.py writing logs/runs/); (4) Core Agentic Engine (src/agent.py TriageAgent + tool_schemas.py + agent_run.py); (5) Caching & Telemetry Layer (src/llm_cache.py SHA-256 + src/pricing.py); and (6) External Integration Layer (src/github_tools.py via PyGithub to GitHub REST API, and Groq SDK to Groq Cloud LPU).

The architecture enforces strict process isolation: `api.py` executes `scripts/triage.py` inside a non-blocking `asyncio` subprocess, allowing synchronous PyGithub and Groq SDK calls to run cleanly while streaming stdout line-by-line over SSE and enabling immediate termination on client disconnect.
5.3 Data Flow Diagrams (DFD)

## 5.3 Data Flow Diagrams (DFD)

5.3.1 DFD Level 0 (Context Diagram)

### 5.3.1 DFD Level 0 (Context Diagram)

Figure 5.2: DFD Level 0 — Context Diagram of GitHub Triage Agent System

> **[FIGURE 5.2: DFD Level 0 — Context Diagram of GitHub Triage Agent System]** (6.0" × 3.5") — Central process bubble labeled '0.0 Autonomous AI GitHub Triage & Orchestration System' linked to three external entities: 'Developer / Maintainer' (sends Repo + Issue # / Stop; receives Live SSE Logs + Run Summary), 'GitHub REST API' (receives Issue/Label Queries + Mutations; returns Issue Metadata + Labels + Comment URL), and 'Groq LLM Inference API' (receives Messages + Tool Schemas; returns Tool Calls / Final Message + Token Usage).

At Level 0, the system acts as a single mediation boundary between human maintainers, GitHub repository state, and Groq LLM reasoning.
5.3.2 DFD Level 1 (Detailed Data Flow Diagram)

### 5.3.2 DFD Level 1 (Detailed Data Flow Diagram)

Figure 5.3: DFD Level 1 — Detailed Internal Data Flow Diagram

> **[FIGURE 5.3: DFD Level 1 — Detailed Internal Data Flow Diagram]** (6.0" × 3.5") — Six numbered processes (1.0 Input Validation & Subprocess Spawn, 2.0 Agent Loop & Prompt Assembly, 3.0 SHA-256 Cache Lookup & LLM Call, 4.0 Tool Dispatch & GitHub Execution, 5.0 Token & USD Cost Calculation, 6.0 Log Serialization & SSE Response) connected to three data stores (D1: .env Config, D2: cache/llm/*.json, D3: logs/runs/*.json) and external Developer, Groq API, and GitHub API entities.

Level 1 exposes how `llm_cache.py` (Process `3.0`) intercepts outbound LLM payloads against `D2`, routing only cache misses to Groq while Process `4.0` executes GitHub REST calls and feeds observations back to `TriageAgent` (`2.0`).
5.4 Entity–Relationship & State Schema (ERD)

## 5.4 Entity–Relationship & State Schema (ERD)

Figure 5.4: Entity–Relationship and Telemetry State Schema (ERD)

> **[FIGURE 5.4: Entity–Relationship and Telemetry State Schema (ERD)]** (6.0" × 3.5") — Crow's-foot ERD showing five entities: AGENT_RUN (PK run_id, repo, issue_number, model, started_at, finished_at, iterations, labels_applied, comment_posted, input_tokens, output_tokens, estimated_cost_usd, success, error) in 1-to-Many relation with TOOL_CALL (PK call_id, FK run_id, iteration, tool_name, arguments_json, result_json, duration_ms), N-to-1 relation to PRICING_RATE (PK model, input_rate_per_1m, output_rate_per_1m), conceptual association to GITHUB_ISSUE, and standalone LLM_CACHE_ENTRY (PK sha256_key16, response_json).

- **AGENT_RUN & TOOL_CALL (`src/agent_run.py`):** Captures complete per-run execution state, latencies (`duration_ms`), token totals, and outcome flags.
- **LLM_CACHE_ENTRY (`src/llm_cache.py`) & PRICING_RATE (`src/pricing.py`):** Stores 16-char SHA-256 cached JSON completions and per-million token USD rate tuples.
5.5 UML Diagrams

## 5.5 UML Diagrams

5.5.1 UML Use Case Diagram

### 5.5.1 UML Use Case Diagram

Figure 5.5: UML Use Case Diagram for Triage & Orchestration System

> **[FIGURE 5.5: UML Use Case Diagram for Triage & Orchestration System]** (6.0" × 3.5") — System boundary box 'Autonomous AI GitHub Triage System' with Developer/Maintainer actor on the left and GitHub API + Groq LLM API actors on the right, containing six use cases: Trigger Issue Triage (Web/CLI), Stream Real-Time Execution Logs, Cancel Active Run, Inspect Issue & Repo Labels (including Apply Labels & Post Comment), Serve/Update SHA-256 Cache, and View Cost & Telemetry Summary.

5.5.2 UML Activity Diagram

### 5.5.2 UML Activity Diagram

Figure 5.6: UML Activity Diagram of the Bounded Multi-Step Triage Loop

> **[FIGURE 5.6: UML Activity Diagram of the Bounded Multi-Step Triage Loop]** (6.0" × 3.5") — Activity diagram starting at Start Node -> Parse Input & Spawn Process -> Initialize AgentRun -> Guard [iteration < 6] -> Check SHA-256 Cache [Hit? Load JSON : Call Groq & Save Cache] -> Accumulate Tokens -> Guard [tool_calls present?] -> Yes: Execute Tool via TOOL_REGISTRY, Track Side Effects, Append Tool Message, Loop; No: Set success=True & Break -> Estimate USD Cost & Write JSON Log -> Emit SSE done & Render Summary -> End Node.

5.5.3 UML Sequence Diagram

### 5.5.3 UML Sequence Diagram

Figure 5.7: UML Sequence Diagram — End-to-End Triage & SSE Streaming

> **[FIGURE 5.7: UML Sequence Diagram — End-to-End Triage & SSE Streaming]** (6.0" × 3.5") — Six lifelines left-to-right: Browser UI (index.html), FastAPI (api.py), CLI Worker (triage.py), TriageAgent (agent.py), LLMCache / Groq API, and GitHubTools / GitHub API, showing GET /api/triage -> create_subprocess_exec -> iterative loop of _call_llm + tool calls -> async yield sse('log') frames -> write JSON log -> yield sse('done', summary) -> renderSummary().

5.6 System Workflow & 5.7 Module-by-Module Design

## 5.6 System Workflow & 5.7 Module-by-Module Design

Each module enforces clean separation of concerns: `api.py` and `static/index.html` manage HTTP/SSE transport and UI rendering; `scripts/triage.py` manages CLI execution and `logs/runs/` persistence; `src/agent.py` and `src/agent_run.py` orchestrate the 6-iteration ReAct loop and telemetry state; `src/tool_schemas.py` and `src/github_tools.py` define JSON contracts and PyGithub wrappers; and `src/llm_cache.py` and `src/pricing.py` govern caching and USD cost accounting.
5.8 Summary

## 5.8 Summary

This chapter documented the architecture, DFD Level 0/1 flows, ERD telemetry schema, UML diagrams, and module designs. Chapter 6 details the hardware and software platform environment supporting this architecture.

---

CHAPTER 6: HARDWARE AND SOFTWARE PLATFORM ENVIRONMENT

# CHAPTER 6: HARDWARE AND SOFTWARE PLATFORM ENVIRONMENT

6.1 Introduction

## 6.1 Introduction

Unlike local deep-learning pipelines that require dedicated GPUs for training or weight inference, an API-driven LLM tool-calling agent offloads neural matrix computation to Groq's cloud LPU infrastructure. Local resource demands center on asynchronous I/O concurrency, low-latency HTTP transport, SHA-256 disk caching, and cross-platform Python execution.
6.2 Hardware Environment

## 6.2 Hardware Environment

6.2.1 Minimum Hardware Requirements

### 6.2.1 Minimum Hardware Requirements

- **Processor:** Dual-core Intel Core i3 (6th Gen+), AMD Ryzen 3, or equivalent 64-bit CPU (`2.0 GHz+`).
- **RAM:** Minimum **4 GB RAM** for running Uvicorn/FastAPI, the `triage.py` subprocess, and a browser session.
- **Storage:** Minimum **500 MB free space** for Python `venv`, dependencies, `cache/llm/`, and `logs/runs/`.
- **Network:** Broadband internet supporting outbound HTTPS (TLS 1.2+) to `api.github.com` and `api.groq.com`.
6.2.2 Recommended Hardware Requirements

### 6.2.2 Recommended Hardware Requirements

- **Processor:** Quad-core Intel Core i5/i7 (8th Gen+), AMD Ryzen 5/7, or Apple Silicon.
- **RAM & Storage:** **8 GB+ RAM** and **NVMe/SATA SSD** for instant JSON cache/log I/O. **No dedicated GPU required.**
6.3 Software Environment

## 6.3 Software Environment

6.3.1 Operating System & Languages

### 6.3.1 Operating System & Languages

Verified on **Ubuntu Linux (22.04/24.04 LTS)** and portable across **Windows 10/11** and **macOS** via **Python 3.10+** (verified on Python 3.11) alongside **HTML5, CSS3, and ES6+ Vanilla JavaScript**.
6.3.2 Required Libraries, SDKs, and Frameworks

### 6.3.2 Required Libraries, SDKs, and Frameworks

| Package / Library | Role in System | Primary Usage |
| --- | --- | --- |
| **FastAPI** | Async Web Framework | Serves `/`, `/image.jpg`, `/api/defaults`, and `/api/triage` SSE endpoint (`api.py`). |
| **Uvicorn** | ASGI Server | Runs FastAPI locally on `127.0.0.1:8000` with async streaming. |
| **Groq Python SDK (`groq`)** | LLM Inference Client | Invokes `chat.completions.create()` with `tools` and validates via `ChatCompletion.model_validate()`. |
| **PyGithub** | GitHub REST Wrapper | Provides authenticated `Github(auth=Auth.Token(...))` issue/label/comment operations. |
| **Pydantic** | Schema Validation | Validates FastAPI query params and Groq `ChatCompletion` response models. |
| **python-dotenv** | Secrets Configuration | Loads `GROQ_API_KEY`, `GITHUB_TOKEN`, `SANDBOX_REPO`, `USE_LLM_CACHE` from `.env`. |
| **pytest** | Automated Testing | Executes integration suites in `tests/` using `pytest.ini` markers. |
| **Python Stdlib** | Core Primitives | `asyncio`, `hashlib` (SHA-256), `dataclasses`, `json`, `pathlib`, `argparse`, `logging`. |

6.3.3 Development Tools

### 6.3.3 Development Tools

Developed in **Visual Studio Code**, isolated with Python `venv` (`requirements.txt`), and version-controlled via **Git & GitHub** (`https://github.com/vivekcodespace-arch/github-triage-agent`).
6.4 Software Platform Stack Architecture

## 6.4 Software Platform Stack Architecture

Figure 6.1: Layered Software Platform Stack Architecture

> **[FIGURE 6.1: Layered Software Platform Stack Architecture]** (6.0" × 3.5") — Five-tier vertical software stack diagram from bottom to top: (1) Host OS & Python 3.10+ venv; (2) Uvicorn ASGI + FastAPI + HTTP/SSE; (3) Orchestration & Persistence (triage.py + agent.py + llm_cache.py SHA-256 + pricing.py + logs/runs/); (4) External SDKs (Groq SDK -> Groq LPU API, PyGithub -> GitHub REST API); and (5) Browser Presentation Layer (HTML5/CSS3/Vanilla JS EventSource UI).

6.5 Platform Suitability Analysis & 6.6 Conclusion

## 6.5 Platform Suitability Analysis & 6.6 Conclusion

- **Why Python + FastAPI + Uvicorn?** First-class SDK support for Groq and PyGithub paired with native `async/await` SSE streaming.
- **Why Groq Cloud LPU API?** Delivers sub-second reasoning turns for 20B–120B parameter models without local GPU hardware.
- **Why Direct SDKs over Heavy Frameworks?** Eliminates abstraction bloat, exposes exact token counts, and simplifies deterministic caching.
- **Why SSE + Vanilla JS?** Unidirectional server-to-client log streaming works natively via browser `EventSource` with zero Node.js build overhead.
With the platform stack justified, Chapter 7 presents visual input/output snapshots across all execution stages.

---

CHAPTER 7: SNAPSHOTS OF INPUT & OUTPUT

# CHAPTER 7: SNAPSHOTS OF INPUT & OUTPUT

7.1 Introduction

## 7.1 Introduction

Execution snapshots validate that every stage of the triage pipeline—server startup, SSE streaming, multi-step tool invocation, GitHub state mutation, SHA-256 disk caching, JSON audit logging, error recovery, and `pytest` verification—operates reliably end-to-end.
7.2 Snapshot 1 – Project Directory & Modular Repository Layout

## 7.2 Snapshot 1 – Project Directory & Modular Repository Layout

Figure 7.1: Main Project Directory & Modular Codebase Layout

> **[FIGURE 7.1: Main Project Directory & Modular Codebase Layout]** (6.0" × 3.5") — VS Code Explorer or terminal tree showing root files (api.py, requirements.txt, pytest.ini), static/index.html, scripts/triage.py, src/ (agent.py, agent_run.py, github_tools.py, llm_cache.py, pricing.py, tool_schemas.py), tests/, cache/llm/, and logs/runs/.

**Description:** Illustrates clean modular separation between transport, CLI entry, core agent orchestration, caching, pricing, and automated integration tests.
7.3 Snapshot 2 – Environment Configuration & FastAPI Server Startup

## 7.3 Snapshot 2 – Environment Configuration & FastAPI Server Startup

Figure 7.2: Terminal Output During Uvicorn/FastAPI Server Startup

> **[FIGURE 7.2: Terminal Output During Uvicorn/FastAPI Server Startup]** (6.0" × 3.5") — Terminal window showing activated Python virtual environment, execution of 'python api.py', and Uvicorn startup confirmation listening on http://127.0.0.1:8000.

**Description:** Confirms `.env` loading via `python-dotenv`, FastAPI app initialization, and ASGI server binding on localhost port 8000.
7.4 Snapshot 3 – Web Dashboard Idle State & Target Input Bar

## 7.4 Snapshot 3 – Web Dashboard Idle State & Target Input Bar

Figure 7.3: Browser Web Dashboard Initial Idle State at http://127.0.0.1:8000

> **[FIGURE 7.3: Browser Web Dashboard Initial Idle State at http://127.0.0.1:8000]** (6.0" × 3.5") — Dark-themed GitHub Triage Agent web UI showing the title header, input bar with SANDBOX_REPO placeholder, Run button, Idle status pill, discovered script path, and output terminal pane.

**Description:** Verifies `GET /api/defaults` discovery and multi-format input readiness (`owner/repo#N`, `#N`, or full GitHub issue URL).
7.5 Snapshot 4 – Live SSE Streaming & Multi-Step Tool Execution

## 7.5 Snapshot 4 – Live SSE Streaming & Multi-Step Tool Execution

Figure 7.4: Live SSE Output Streaming Multi-Step Tool Invocations

> **[FIGURE 7.4: Live SSE Output Streaming Multi-Step Tool Invocations]** (6.0" × 3.5") — Browser UI mid-execution showing animated Running spinner pill, Stop button, incrementing timer, and color-coded log lines for get_issue, list_available_labels, add_labels_to_issue, and post_comment.

**Description:** Demonstrates unbuffered subprocess streaming over `/api/triage` (`EventSource`) and visual line classification in real time.
7.6 Snapshot 5 – Post-Run Summary Cards & Telemetry Display

## 7.6 Snapshot 5 – Post-Run Summary Cards & Telemetry Display

Figure 7.5: Completed Triage Run with Telemetry Summary Cards

> **[FIGURE 7.5: Completed Triage Run with Telemetry Summary Cards]** (6.0" × 3.5") — Completed web UI for issue #8 showing green Completed pill, '=== Triage Complete ===' output, and seven summary cards (Success: Yes, Iterations: 5, Tool calls: 4, Labels: question, Comment: Posted, Tokens: 4309 in / 453 out, Est. cost: $0.000459).

**Description:** Validates parsing of the persisted run log on process completion and structured rendering of cost and token telemetry.
7.7 Snapshot 6 – GitHub Issue Before & After Automated Triage

## 7.7 Snapshot 6 – GitHub Issue Before & After Automated Triage

Figure 7.6: GitHub Issue Thread Showing Applied Label and AI Comment

> **[FIGURE 7.6: GitHub Issue Thread Showing Applied Label and AI Comment]** (6.0" × 3.5") — GitHub web page for vivekcodespace-arch/agent-sandbox/issues/8 displaying the newly attached 'question' label badge and the posted Markdown comment politely requesting device/browser details, screenshots, and reproduction steps.

**Description:** Proves live GitHub REST API side effects executed by `add_labels_to_issue` and `post_comment`.
7.8 Snapshot 7 – Persistent Run Audit Log (logs/runs/*.json)

## 7.8 Snapshot 7 – Persistent Run Audit Log (logs/runs/*.json)

Figure 7.7: Structured AgentRun JSON Audit Log in logs/runs/

> **[FIGURE 7.7: Structured AgentRun JSON Audit Log in logs/runs/]** (6.0" × 3.5") — Formatted JSON file inside logs/runs/ (e.g., 2026-12-03T14-17-48.680427_8.json) showing repo, issue_number, model, iterations, labels_applied, comment_posted, token counts, estimated_cost_usd, and nested tool_calls with duration_ms.

**Description:** Demonstrates full audit traceability via `AgentRun.to_dict()` JSON serialization.
7.9 Snapshot 8 – SHA-256 Deterministic LLM Disk Cache (cache/llm/*.json)

## 7.9 Snapshot 8 – SHA-256 Deterministic LLM Disk Cache (cache/llm/*.json)

Figure 7.8: Content-Addressed SHA-256 Cache Directory & JSON Payload

> **[FIGURE 7.8: Content-Addressed SHA-256 Cache Directory & JSON Payload]** (6.0" × 3.5") — Editor split view displaying 16-character hexadecimal .json files in cache/llm/ alongside a cached ChatCompletion JSON payload containing tool_calls and usage metadata.

**Description:** Confirms deterministic SHA-256 request caching (`src/llm_cache.py`) for zero-cost offline replay.
7.10 Snapshot 9 – Graceful Error Handling on Missing Issue

## 7.10 Snapshot 9 – Graceful Error Handling on Missing Issue

Figure 7.9: Fault-Tolerant Handling of Non-Existent Issue #12

> **[FIGURE 7.9: Fault-Tolerant Handling of Non-Existent Issue #12]** (6.0" × 3.5") — Log/UI view for non-existent issue #12 showing get_issue returning 'GitHub API error: Not Found', labels_applied remaining empty, comment_posted: false, and a clean informative final message.

**Description:** Validates defensive exception catching in `github_tools.py` and graceful reasoning recovery in `TriageAgent`.
7.11 Snapshot 10 – Automated Integration Test Execution (pytest)

## 7.11 Snapshot 10 – Automated Integration Test Execution (pytest)

Figure 7.10: Pytest Integration Test Suite Execution Output

> **[FIGURE 7.10: Pytest Integration Test Suite Execution Output]** (6.0" × 3.5") — Terminal output running pytest on tests/test_github_tools.py and tests/test_agent.py showing green PASSED results for issue retrieval, error handling, label listing/adding, comment posting, and cost recording.

**Description:** Verifies end-to-end compliance with functional and telemetry requirements against `SANDBOX_REPO`.
7.12 Importance of Snapshots & 7.13 Conclusion

## 7.12 Importance of Snapshots & 7.13 Conclusion

These ten snapshots empirically validate every requirement from `FR1` through `FR8`, bridging architectural diagrams with live execution evidence. Chapter 8 presents the complete source code implementation.

---

CHAPTER 8: CODING

# CHAPTER 8: CODING

8.1 Introduction

## 8.1 Introduction

This chapter presents the complete modular source code implementing the **Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System**. Each module is formatted inside a shaded `Consolas` code container preserving exact Python/HTML indentation, accompanied by concise explanations of its responsibilities.
8.2 FastAPI & SSE Streaming Server (api.py)

## 8.2 FastAPI & SSE Streaming Server (api.py)


```python
"""Web UI for the GitHub triage agent.

Serves a single page and streams `triage.py` output to it line by line over SSE.
Run from the repo root:   python server.py
Then open http://127.0.0.1:8000
"""
import asyncio
import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse, StreamingResponse

load_dotenv()

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"

# Where the project's own packages live, so `from src.agent import ...` resolves
# and `logs/runs` is written in the usual place. triage.py may sit elsewhere.
PROJECT_ROOT = ROOT

SEARCH_DIRS = [".", "scripts", "bin", "cli", "src", "app"]


def find_triage_script() -> Path | None:
    """Locate triage.py: explicit env var, then the usual places, then a shallow scan."""
    override = os.getenv("TRIAGE_SCRIPT")
    if override:
        candidate = Path(override).expanduser()
        if not candidate.is_absolute():
            candidate = PROJECT_ROOT / candidate
        return candidate if candidate.is_file() else None

    for folder in SEARCH_DIRS:
        candidate = PROJECT_ROOT / folder / "triage.py"
        if candidate.is_file():
            return candidate

    for candidate in sorted(PROJECT_ROOT.glob("*/*/triage.py")):
        if ".venv" not in candidate.parts and "site-packages" not in candidate.parts:
            return candidate
    return None


def nearby_scripts() -> list[str]:
    """Top-level .py files, to make a 'not found' error actionable."""
    found = []
    for folder in SEARCH_DIRS:
        d = PROJECT_ROOT / folder
        if d.is_dir():
            for f in sorted(d.glob("*.py")):
                found.append(str(f.relative_to(PROJECT_ROOT)))
    return found[:20]

app = FastAPI(title="Triage Agent UI")

FULL_LOG_RE = re.compile(r"Full log:\s*(.+)$")


def sse(event: str, data: dict) -> str:
    """Format one Server-Sent Event frame."""
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


async def run_triage(repo: str, issue: int):
    """Spawn triage.py and yield its output one line at a time."""
    script = find_triage_script()
    if script is None:
        seen = nearby_scripts()
        hint = ("Python files I can see: " + ", ".join(seen)) if seen else "No .py files found nearby."
        yield sse("error_event", {"message":
            f"Could not find triage.py under {PROJECT_ROOT}.\n{hint}\n"
            f"Set TRIAGE_SCRIPT in your .env to its path, for example "
            f"TRIAGE_SCRIPT=scripts/triage.py"})
        return

    rel = script.relative_to(PROJECT_ROOT) if script.is_relative_to(PROJECT_ROOT) else script
    cmd = [sys.executable, "-u", str(script), "--repo", repo, "--issue", str(issue)]
    shown = f"python {rel} --repo {repo} --issue {issue}"
    yield sse("log", {"line": f"$ {shown}", "stream": "meta"})

    # Run from the project root so `src/` imports and `logs/runs` behave as on the CLI.
    existing_path = os.environ.get("PYTHONPATH", "")
    py_path = str(PROJECT_ROOT) + (os.pathsep + existing_path if existing_path else "")
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONPATH": py_path}
    proc = await asyncio.create_subprocess_exec(
        *cmd,
        cwd=str(PROJECT_ROOT),
        env=env,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.STDOUT,
    )

    run_path = None
    try:
        assert proc.stdout is not None
        async for raw in proc.stdout:
            line = raw.decode("utf-8", errors="replace").rstrip("\n")
            match = FULL_LOG_RE.search(line)
            if match:
                run_path = match.group(1).strip()
            yield sse("log", {"line": line, "stream": "out"})
    except asyncio.CancelledError:
        # Browser disconnected or the user hit Stop.
        proc.terminate()
        raise

    code = await proc.wait()

    summary = None
    if run_path:
        candidate = (PROJECT_ROOT / run_path).resolve()
        try:
            summary = json.loads(candidate.read_text())
        except (OSError, json.JSONDecodeError):
            summary = None

    yield sse("done", {"exit_code": code, "summary": summary})


@app.get("/api/triage")
async def triage_stream(
    repo: str = Query(..., min_length=3),
    issue: int = Query(..., ge=1),
):
    return StreamingResponse(
        run_triage(repo, issue),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@app.get("/api/defaults")
async def defaults():
    script = find_triage_script()
    return {
        "repo": os.getenv("SANDBOX_REPO", ""),
        "script": str(script) if script else None,
        "project_root": str(PROJECT_ROOT),
        "nearby": nearby_scripts() if script is None else [],
    }


@app.get("/image.jpg")
def get_background_image():
    image_path = Path(__file__).resolve().parent / "image.jpg"
    return FileResponse(image_path)

@app.get("/")
async def index():
    return FileResponse(STATIC / "index.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Explanation:** Exposes FastAPI routes (`/`, `/image.jpg`, `/api/defaults`, `/api/triage`), spawns `scripts/triage.py` asynchronously with `PYTHONUNBUFFERED=1`, streams stdout over SSE, and terminates child processes cleanly on `asyncio.CancelledError`.
8.3 Core Agentic Loop (src/agent.py)

## 8.3 Core Agentic Loop (src/agent.py)


```python
"""The triage agent. Runs the LLM loop with GitHub tools and returns an AgentRun."""
import json
import logging
import os
import time
from typing import Optional

from dotenv import load_dotenv
from groq import Groq

from src.agent_run import AgentRun, ToolCall
from src.llm_cache import cached_call
from src.pricing import estimate_cost
from src.tool_schemas import TOOLS, TOOL_REGISTRY

load_dotenv()
log = logging.getLogger(__name__)

DEFAULT_MODEL = "openai/gpt-oss-20b"
DEFAULT_MAX_ITERATIONS = 6

SYSTEM_INSTRUCTION = """You are a GitHub issue triage assistant. Your job is to analyze
new issues and take appropriate actions to help maintainers.

For every issue, follow this process:

1. Call get_issue to read the full issue content.
2. Call list_available_labels to see which labels exist in the repo.
3. Based on the issue content, choose 1 to 3 appropriate labels from the available list.
   Common categories: bug, enhancement, question, documentation, help wanted.
4. Call add_labels_to_issue with your chosen labels.
5. Call post_comment to acknowledge the issue. If it's a bug missing key info
   (reproduction steps, version, environment), politely ask for those details.
   Keep comments friendly, concise, and helpful. Do not sign the comment.
6. Stop. Do not repeat calls you have already made successfully.

Rules:
- Only use label names that appear in list_available_labels output.
- Do not add labels that are already present on the issue.
- If a tool call returns an error, read the error message and adjust, do not blindly retry.
- Do not call get_issue more than once per issue."""


class TriageAgent:
    def __init__(self, model: str = DEFAULT_MODEL, max_iterations: int = DEFAULT_MAX_ITERATIONS):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY not set in .env")
        self.client = Groq(api_key=api_key)
        self.model = model
        self.max_iterations = max_iterations

    def triage(self, repo: str, issue_number: int) -> AgentRun:
        """Triage one issue. Always returns an AgentRun, even on failure."""
        run = AgentRun(repo=repo, issue_number=issue_number, model=self.model)

        messages = [
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": f"Please triage issue #{issue_number} in the repo {repo}."},
        ]

        try:
            for i in range(self.max_iterations):
                run.iterations = i + 1
                log.info("Iteration %d for %s#%d", i + 1, repo, issue_number)

                response = self._call_llm(messages)
                msg = response.choices[0].message

                # Track token usage
                if response.usage:
                    run.input_tokens += response.usage.prompt_tokens
                    run.output_tokens += response.usage.completion_tokens

                # print("Tool call from here->")
                # print(msg.tool_calls)
                # print("It ends here")

                messages.append({
                    "role": "assistant",
                    "content": msg.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {"name": tc.function.name, "arguments": tc.function.arguments},
                        }
                        for tc in (msg.tool_calls or [])
                    ] if msg.tool_calls else None,
                })

                if not msg.tool_calls:
                    run.final_message = msg.content or ""
                    run.success = True
                    break

                for tc in msg.tool_calls:
                    print(f"Function name-> ${tc.function.name} and arguments ${tc.function.arguments}")
                    result, duration = self._execute_tool(tc.function.name, tc.function.arguments)
                    run.tool_calls.append(ToolCall(
                        iteration=i + 1,
                        tool_name=tc.function.name,
                        arguments=json.loads(tc.function.arguments),
                        result=result,
                        duration_ms=duration,
                    ))
                    self._track_side_effects(tc.function.name, result, run)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": json.dumps(result),
                    })
            else:
                run.error = f"Hit max_iterations={self.max_iterations} without stopping"
                log.warning(run.error)

        except Exception as e:
            log.exception("Agent crashed on %s#%d", repo, issue_number)
            run.error = f"{type(e).__name__}: {e}"
            run.success = False

        run.estimated_cost_usd = estimate_cost(self.model, run.input_tokens, run.output_tokens)
        run.finished_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        return run

    def _call_llm(self, messages: list[dict]):
        """Call the LLM, using cache if enabled. Cache key includes model + full messages."""
        cache_payload = {"model": self.model, "messages": messages, "tools": TOOLS}

        def do_call():
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
            )
            return resp.model_dump()

        raw = cached_call(cache_payload, do_call)
        # Reconstruct into a shape our code can use
        from groq.types.chat.chat_completion import ChatCompletion
        return ChatCompletion.model_validate(raw)

    def _execute_tool(self, name: str, arguments_json: str) -> tuple[dict, float]:
        try:
            args = json.loads(arguments_json)
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON arguments: {e}"}, 0.0

        fn = TOOL_REGISTRY.get(name)
        if fn is None:
            return {"error": f"Unknown tool: {name}"}, 0.0

        start = time.perf_counter()
        try:
            result = fn(**args)
        except Exception as e:
            log.exception("Tool %s raised", name)
            result = {"error": f"{type(e).__name__}: {e}"}
        duration_ms = (time.perf_counter() - start) * 1000
        return result, duration_ms

    def _track_side_effects(self, tool_name: str, result: dict, run: AgentRun) -> None:
        """Update the AgentRun with what the tool actually did in the world."""
        if tool_name == "add_labels_to_issue" and result.get("success"):
            run.labels_applied = result.get("labels_after", [])
        elif tool_name == "post_comment" and result.get("success"):
            run.comment_posted = True


def triage_issue(repo: str, issue_number: int, **kwargs) -> AgentRun:
    """Convenience function for one-off triage."""
    return TriageAgent(**kwargs).triage(repo, issue_number)
```

**Explanation:** Implements `TriageAgent` (`DEFAULT_MODEL = "openai/gpt-oss-20b"`, `DEFAULT_MAX_ITERATIONS = 6`), coordinating cached Groq calls, token accumulation, safe tool execution, side-effect tracking, and exception containment.
8.4 Telemetry Data Models (src/agent_run.py)

## 8.4 Telemetry Data Models (src/agent_run.py)


```python
"""Data structures for recording an agent's execution."""
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Any


@dataclass
class ToolCall:
    """One tool call the agent made."""
    iteration: int
    tool_name: str
    arguments: dict[str, Any]
    result: dict[str, Any]
    duration_ms: float


@dataclass
class AgentRun:
    """Complete record of one agent execution on one issue."""
    repo: str
    issue_number: int
    model: str
    started_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    finished_at: str = ""
    iterations: int = 0
    tool_calls: list[ToolCall] = field(default_factory=list)
    final_message: str = ""
    labels_applied: list[str] = field(default_factory=list)
    comment_posted: bool = False
    input_tokens: int = 0
    output_tokens: int = 0
    estimated_cost_usd: float = 0.0
    success: bool = False
    error: str = ""

    def to_dict(self) -> dict:
        d = asdict(self)
        d["tool_calls"] = [asdict(tc) for tc in self.tool_calls]
        return d
```

**Explanation:** Defines typed `ToolCall` and `AgentRun` dataclasses with `to_dict()` serialization for uniform audit logging and UI summary rendering.
8.5 Tool Schemas & Registry (src/tool_schemas.py)

## 8.5 Tool Schemas & Registry (src/tool_schemas.py)


```python
"""Tool declarations for Gemini function calling.

Each entry mirrors a function in github_tools.py. Descriptions here are what
the LLM actually reads when deciding whether to call a tool, so they need to
be clear and specific.
"""
from google.genai import types
from src import github_tools

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_issue",
            "description": "Fetch a GitHub issue's title, body, author, current labels, and state.",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo": {"type": "string", "description": "Full repo name, 'owner/name'."},
                    "issue_number": {"type": "integer", "description": "The issue number."},
                },
                "required": ["repo", "issue_number"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_available_labels",
            "description": "List all labels that exist in the repo. Call before adding labels.",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo": {"type": "string", "description": "Full repo name, 'owner/name'."},
                },
                "required": ["repo"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_labels_to_issue",
            "description": "Add labels to an issue. Labels must already exist in the repo.",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo": {"type": "string", "description": "Full repo name, 'owner/name'."},
                    "issue_number": {"type": "integer", "description": "The issue number."},
                    "labels": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of label names to add.",
                    },
                },
                "required": ["repo", "issue_number", "labels"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "post_comment",
            "description": "Post a Markdown comment on a GitHub issue.",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo": {"type": "string", "description": "Full repo name, 'owner/name'."},
                    "issue_number": {"type": "integer", "description": "The issue number."},
                    "body": {"type": "string", "description": "Markdown comment body."},
                },
                "required": ["repo", "issue_number", "body"],
            },
        },
    },
]



TOOL_REGISTRY = {
    "get_issue": github_tools.get_issue,
    "list_available_labels": github_tools.list_available_labels,
    "add_labels_to_issue": github_tools.add_labels_to_issue,
    "post_comment": github_tools.post_comment,
}
```

**Explanation:** Declares the OpenAI/Groq JSON Schema `TOOLS` definitions (`get_issue`, `list_available_labels`, `add_labels_to_issue`, `post_comment`) and `TOOL_REGISTRY` function mapping.
8.6 GitHub REST API Tools (src/github_tools.py)

## 8.6 GitHub REST API Tools (src/github_tools.py)


```python
"""Thin wrappers around the GitHub API for use as agent tools.

Each function is designed to be called by an LLM through tool calling.
Every function accepts primitive types (strings, ints, lists) so the LLM
can invoke them, and returns dicts that are easy to serialize.
"""
import os
from typing import Optional
from dotenv import load_dotenv
from github import Github, Auth
from github.GithubException import GithubException

load_dotenv()

_gh_client: Optional[Github] = None


def _client() -> Github:
    """Lazy singleton for the authenticated GitHub client."""
    global _gh_client
    if _gh_client is None:
        token = os.getenv("GITHUB_TOKEN")
        if not token:
            raise RuntimeError("GITHUB_TOKEN not set in .env")
        _gh_client = Github(auth=Auth.Token(token))
    return _gh_client


def get_issue(repo: str, issue_number: int) -> dict:
    """Fetch a single issue's title, body, current labels, and author.

    Args:
        repo: Full repo name in "owner/name" format, e.g. "myuser/agent-sandbox".
        issue_number: The issue number (not the ID).

    Returns:
        Dict with keys: number, title, body, author, current_labels, state, url.
    """
    try:
        r = _client().get_repo(repo)
        issue = r.get_issue(issue_number)
        return {
            "number": issue.number,
            "title": issue.title,
            "body": issue.body or "",
            "author": issue.user.login,
            "current_labels": [l.name for l in issue.labels],
            "state": issue.state,
            "url": issue.html_url,
        }
    except GithubException as e:
        return {"error": f"GitHub API error: {e.data.get('message', str(e))}"}


def list_available_labels(repo: str) -> dict:
    """List all labels that exist in the repo, so the LLM knows what it can use.

    Args:
        repo: Full repo name in "owner/name" format.

    Returns:
        Dict with key "labels": a list of {name, description, color} entries.
    """
    try:
        r = _client().get_repo(repo)
        return {
            "labels": [
                {"name": l.name, "description": l.description or "", "color": l.color}
                for l in r.get_labels()
            ]
        }
    except GithubException as e:
        return {"error": f"GitHub API error: {e.data.get('message', str(e))}"}


def add_labels_to_issue(repo: str, issue_number: int, labels: list[str]) -> dict:
    """Add one or more labels to an issue. Existing labels are preserved.

    Args:
        repo: Full repo name in "owner/name" format.
        issue_number: The issue number.
        labels: List of label names to add. All must already exist on the repo.

    Returns:
        Dict with keys: success, labels_after.
    """
    try:
        r = _client().get_repo(repo)
        issue = r.get_issue(issue_number)
        for label in labels:
            issue.add_to_labels(label)
        issue = r.get_issue(issue_number)    # refresh
        return {
            "success": True,
            "labels_after": [l.name for l in issue.labels],
        }
    except GithubException as e:
        return {"success": False, "error": f"GitHub API error: {e.data.get('message', str(e))}"}


def post_comment(repo: str, issue_number: int, body: str) -> dict:
    """Post a comment on an issue.

    Args:
        repo: Full repo name in "owner/name" format.
        issue_number: The issue number.
        body: Markdown-formatted comment body.

    Returns:
        Dict with keys: success, comment_id, comment_url.
    """
    try:
        r = _client().get_repo(repo)
        issue = r.get_issue(issue_number)
        comment = issue.create_comment(body)
        return {
            "success": True,
            "comment_id": comment.id,
            "comment_url": comment.html_url,
        }
    except GithubException as e:
        return {"success": False, "error": f"GitHub API error: {e.data.get('message', str(e))}"}
```

**Explanation:** Wraps PyGithub in a lazy singleton `_client()` authenticated via `GITHUB_TOKEN`, returning JSON-serializable dictionaries and catching `GithubException` gracefully.
8.7 Deterministic SHA-256 Disk Cache (src/llm_cache.py)

## 8.7 Deterministic SHA-256 Disk Cache (src/llm_cache.py)


```python
"""Disk cache for LLM responses during development.

Same input → cached response, no API call, no cost. Set USE_LLM_CACHE=false
in .env before running real evaluations, so you get fresh responses.
"""
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Callable

CACHE_DIR = Path("cache/llm")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def _cache_key(payload: dict) -> str:
    serialized = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.sha256(serialized.encode()).hexdigest()[:16]


def cached_call(payload: dict, call_fn: Callable[[], Any]) -> Any:
    if os.getenv("USE_LLM_CACHE", "true").lower() != "true":
        return call_fn()

    key = _cache_key(payload)
    cache_file = CACHE_DIR / f"{key}.json"

    if cache_file.exists():
        return json.loads(cache_file.read_text())

    result = call_fn()
    cache_file.write_text(json.dumps(result, default=str))
    return result
```

**Explanation:** Hashes normalized LLM payloads into 16-char SHA-256 keys under `cache/llm/`, enabling zero-cost deterministic replay when `USE_LLM_CACHE=true`.
8.8 Token Cost Estimation Module (src/pricing.py)

## 8.8 Token Cost Estimation Module (src/pricing.py)


```python
"""Token pricing per model, in USD per million tokens.

Keep this in sync with Groq's pricing page. Prices change; if a model isn't
listed, cost estimation returns 0 and logs a warning.
"""
import logging

log = logging.getLogger(__name__)

PRICING = {
    # (input $/M tokens, output $/M tokens)
    "openai/gpt-oss-20b": (0.075, 0.30),
    "openai/gpt-oss-120b": (0.15, 0.60),
    "qwen/qwen3.8-27b": (0.80, 4.00),
}


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    if model not in PRICING:
        log.warning("No pricing info for %s, cost will be reported as 0", model)
        return 0.0
    in_rate, out_rate = PRICING[model]
    return (input_tokens / 1_000_000) * in_rate + (output_tokens / 1_000_000) * out_rate
```

**Explanation:** Maintains per-million token USD pricing rates in `PRICING` and computes `estimate_cost()` with warning fallback for unlisted models.
8.9 CLI Runner & Run Persistence (scripts/triage.py)

## 8.9 CLI Runner & Run Persistence (scripts/triage.py)


```python
"""Triage one issue and save the AgentRun to disk."""
import argparse
import json
import logging
import os
from pathlib import Path
from dotenv import load_dotenv

from src.agent import triage_issue

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

RUNS_DIR = Path("logs/runs")
RUNS_DIR.mkdir(parents=True, exist_ok=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=os.getenv("SANDBOX_REPO"))
    parser.add_argument("--issue", type=int, required=True)
    args = parser.parse_args()

    if not args.repo:
        raise SystemExit("Set --repo or SANDBOX_REPO in .env")

    run = triage_issue(args.repo, args.issue)

    # Persist the full run
    run_path = RUNS_DIR / f"{run.started_at.replace(':', '-')}_{args.issue}.json"
    run_path.write_text(json.dumps(run.to_dict(), indent=2, default=str))

    print(f"\n=== Triage Complete ===")
    print(f"  Success: {run.success}")
    print(f"  Iterations: {run.iterations}")
    print(f"  Labels applied: {run.labels_applied}")
    print(f"  Comment posted: {run.comment_posted}")
    print(f"  Tokens: {run.input_tokens} in / {run.output_tokens} out")
    print(f"  Estimated cost: ${run.estimated_cost_usd:.6f}")
    print(f"  Full log: {run_path}")
    if run.error:
        print(f"  ERROR: {run.error}")


if __name__ == "__main__":
    main()
```

**Explanation:** Provides the CLI entry point (`--repo`, `--issue`), runs `triage_issue()`, writes `logs/runs/<timestamp>_<issue>.json`, and outputs machine-parseable `Full log:` paths.
8.10 Real-Time Web Interface (static/index.html)

## 8.10 Real-Time Web Interface (static/index.html)


```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Triage Agent</title>
<style>
  :root {
    --bg-0: #0b1020;
    --bg-1: #121a33;
    --panel: #10172b;
    --panel-2: #0a0f1e;
    --line: #233150;
    --text: #e6ecff;
    --muted: #8a97b8;
    --accent: #6ea8ff;
    --ok: #3ddc97;
    --err: #ff6b7a;
    --warn: #ffc857;
  }
  * { box-sizing: border-box; }

  body {
    margin: 0;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 48px 20px 64px;
    font-family: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    color: var(--text);
    background:
      linear-gradient(rgba(11, 16, 32, 0.78), rgba(18, 26, 51, 0.85)),
      url("/image.jpg") center / cover no-repeat fixed;
  }


  .wrap { width: 100%; max-width: 820px; }
  header { text-align: center; margin-bottom: 28px; }
  h1 { margin: 0 0 6px; font-size: 26px; letter-spacing: -0.02em; font-weight: 650; }
  .sub { margin: 0; color: var(--muted); font-size: 14px; }

  .bar {
    display: flex;
    gap: 10px;
    align-items: center;
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 10px;
    box-shadow: 0 12px 30px rgba(0,0,0,.35);
  }
  .bar:focus-within { border-color: var(--accent); }
  input {
    flex: 1;
    min-width: 0;
    background: transparent;
    border: 0;
    outline: none;
    color: var(--text);
    font-size: 16px;
    padding: 10px 12px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  }
  input::placeholder { color: #5e6c8d; }
  button {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    border: 0;
    border-radius: 10px;
    padding: 11px 18px;
    font-size: 15px;
    font-weight: 600;
    color: #06111f;
    background: var(--accent);
    cursor: pointer;
  }
  button:disabled { opacity: .55; cursor: not-allowed; }
  button.ghost {
    background: transparent;
    color: var(--muted);
    border: 1px solid var(--line);
  }

  .statusrow {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 16px 2px 10px;
    font-size: 13px;
    color: var(--muted);
  }
  .pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 12px;
    border-radius: 999px;
    border: 1px solid var(--line);
    background: var(--panel-2);
    font-weight: 600;
  }
  .dot { width: 9px; height: 9px; border-radius: 50%; background: #4a5878; }
  .spinner {
    width: 13px; height: 13px;
    border: 2px solid rgba(110,168,255,.25);
    border-top-color: var(--accent);
    border-radius: 50%;
    animation: spin .7s linear infinite;
  }
  @keyframes spin { to { transform: rotate(360deg); } }
  .pill.running { color: var(--accent); border-color: rgba(110,168,255,.4); }
  .pill.done { color: var(--ok); border-color: rgba(61,220,151,.4); }
  .pill.failed { color: var(--err); border-color: rgba(255,107,122,.4); }
  .elapsed { margin-left: auto; font-variant-numeric: tabular-nums; }

  pre#out {
    margin: 0;
    height: 420px;
    overflow-y: auto;
    background: var(--panel-2);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 16px 18px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 13px;
    line-height: 1.6;
    white-space: pre-wrap;
    word-break: break-word;
  }
  .l-meta { color: #6f7fa6; }
  .l-tool { color: var(--accent); }
  .l-ok   { color: var(--ok); }
  .l-err  { color: var(--err); }
  .l-warn { color: var(--warn); }
  .idle   { color: #4e5c7d; }

  .cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin-top: 14px;
  }
  .card {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 12px 14px;
  }
  .card .k { font-size: 11px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); }
  .card .v { font-size: 16px; font-weight: 650; margin-top: 4px; font-variant-numeric: tabular-nums; }
  .hidden { display: none; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>GitHub Triage Agent</h1>
    <p class="sub">Enter an issue to label and comment on. Use <code>owner/repo#12</code>, or just <code>12</code> for the default repo.</p>
  </header>

  <form class="bar" id="form" autocomplete="off">
    <input id="cmd" placeholder="owner/repo#12" spellcheck="false" autofocus>
    <button id="run" type="submit">
      <span id="btnIcon" class="dot"></span>
      <span id="btnText">Run</span>
    </button>
    <button id="stop" type="button" class="ghost hidden">Stop</button>
  </form>

  <div class="statusrow">
    <span class="pill" id="pill"><span class="dot" id="pillIcon"></span><span id="pillText">Idle</span></span>
    <span id="target"></span>
    <span class="elapsed" id="elapsed"></span>
  </div>

  <pre id="out"><span class="idle">Output will appear here, line by line.</span></pre>

  <div class="cards hidden" id="cards"></div>
</div>

<script>
const form = document.getElementById("form");
const cmd = document.getElementById("cmd");
const runBtn = document.getElementById("run");
const stopBtn = document.getElementById("stop");
const btnIcon = document.getElementById("btnIcon");
const btnText = document.getElementById("btnText");
const pill = document.getElementById("pill");
const pillIcon = document.getElementById("pillIcon");
const pillText = document.getElementById("pillText");
const target = document.getElementById("target");
const elapsed = document.getElementById("elapsed");
const out = document.getElementById("out");
const cards = document.getElementById("cards");

let source = null;
let timer = null;
let startedAt = 0;
let defaultRepo = "";

fetch("/api/defaults")
  .then(r => r.json())
  .then(d => {
    defaultRepo = d.repo || "";
    if (defaultRepo) cmd.placeholder = defaultRepo + "#12   (or just 12)";
    if (!d.script) {
      out.innerHTML = "";
      const msg = "Could not find triage.py under " + d.project_root + "\n"
        + (d.nearby.length ? "Python files I can see: " + d.nearby.join(", ") + "\n" : "")
        + "Set TRIAGE_SCRIPT in your .env to its path, for example TRIAGE_SCRIPT=scripts/triage.py";
      append(msg);
      out.lastChild.className = "l-err";
      setStatus("failed", "Script not found");
    } else {
      target.textContent = d.script;
    }
  })
  .catch(() => {});

function parseCommand(raw) {
  const text = raw.trim();
  if (!text) return { error: "Type an issue number first." };

  let m = text.match(/^([\w.-]+\/[\w.-]+)\s*(?:#|\s)\s*(\d+)$/);
  if (m) return { repo: m[1], issue: parseInt(m[2], 10) };

  m = text.match(/^#?(\d+)$/);
  if (m) {
    if (!defaultRepo) return { error: "No default repo. Set SANDBOX_REPO in .env, or type owner/repo#12." };
    return { repo: defaultRepo, issue: parseInt(m[1], 10) };
  }

  m = text.match(/github\.com\/([\w.-]+\/[\w.-]+)\/issues\/(\d+)/);
  if (m) return { repo: m[1], issue: parseInt(m[2], 10) };

  return { error: "Could not read that. Try owner/repo#12, a number, or an issue URL." };
}

function classify(line) {
  const t = line.trim();
  if (/^\$/.test(t)) return "l-meta";
  if (/\bERROR\b|Traceback|\berror\b/i.test(t)) return "l-err";
  if (/\bWARNING\b/.test(t)) return "l-warn";
  if (/^===|^\s*Success:|^\s*Labels applied:/.test(t)) return "l-ok";
  if (/^Function name->|^\d{4}-\d{2}-\d{2}/.test(t)) return "l-tool";
  return "";
}

function append(line) {
  const atBottom = out.scrollHeight - out.scrollTop - out.clientHeight < 40;
  const el = document.createElement("div");
  const cls = classify(line);
  if (cls) el.className = cls;
  el.textContent = line === "" ? " " : line;
  out.appendChild(el);
  if (atBottom) out.scrollTop = out.scrollHeight;
}

function setStatus(state, text) {
  pill.className = "pill " + state;
  pillText.textContent = text;
  pillIcon.className = state === "running" ? "spinner" : "dot";
  pillIcon.style.background = state === "running" ? "" : "#4a5878";
  if (state === "running") {
    btnIcon.className = "spinner";
    btnText.textContent = "Running";
  } else {
    btnIcon.className = "dot";
    btnText.textContent = "Run";
  }
}

function tick() {
  const s = (Date.now() - startedAt) / 1000;
  elapsed.textContent = s.toFixed(1) + "s";
}

function stopRun(message) {
  if (source) { source.close(); source = null; }
  if (timer) { clearInterval(timer); timer = null; }
  runBtn.disabled = false;
  cmd.disabled = false;
  stopBtn.classList.add("hidden");
  if (message) append(message);
}

function renderSummary(summary) {
  cards.innerHTML = "";
  if (!summary) { cards.classList.add("hidden"); return; }
  const cost = typeof summary.estimated_cost_usd === "number"
    ? "$" + summary.estimated_cost_usd.toFixed(6) : "n/a";
  const items = [
    ["Success", summary.success ? "Yes" : "No"],
    ["Iterations", summary.iterations],
    ["Tool calls", (summary.tool_calls || []).length],
    ["Labels", (summary.labels_applied || []).join(", ") || "none"],
    ["Comment", summary.comment_posted ? "Posted" : "No"],
    ["Tokens", `${summary.input_tokens} in / ${summary.output_tokens} out`],
    ["Est. cost", cost],
  ];
  for (const [k, v] of items) {
    const d = document.createElement("div");
    d.className = "card";
    d.innerHTML = `<div class="k"></div><div class="v"></div>`;
    d.querySelector(".k").textContent = k;
    d.querySelector(".v").textContent = v;
    cards.appendChild(d);
  }
  cards.classList.remove("hidden");
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  if (source) return;

  const parsed = parseCommand(cmd.value);
  if (parsed.error) {
    out.innerHTML = "";
    append(parsed.error);
    out.lastChild.className = "l-err";
    setStatus("failed", "Invalid input");
    return;
  }

  out.innerHTML = "";
  cards.classList.add("hidden");
  target.textContent = `${parsed.repo} #${parsed.issue}`;
  runBtn.disabled = true;
  cmd.disabled = true;
  stopBtn.classList.remove("hidden");
  setStatus("running", "Running");
  startedAt = Date.now();
  tick();
  timer = setInterval(tick, 100);

  const url = `/api/triage?repo=${encodeURIComponent(parsed.repo)}&issue=${parsed.issue}`;
  source = new EventSource(url);

  source.addEventListener("log", (ev) => append(JSON.parse(ev.data).line));

  source.addEventListener("error_event", (ev) => {
    append(JSON.parse(ev.data).message);
    setStatus("failed", "Failed");
    stopRun(null);
  });

  source.addEventListener("done", (ev) => {
    const d = JSON.parse(ev.data);
    const ok = d.exit_code === 0 && (!d.summary || d.summary.success);
    setStatus(ok ? "done" : "failed", ok ? "Completed" : "Failed");
    pillIcon.className = "dot";
    pillIcon.style.background = ok ? "var(--ok)" : "var(--err)";
    renderSummary(d.summary);
    stopRun(null);
  });

  source.onerror = () => {
    if (!source) return;
    setStatus("failed", "Connection lost");
    stopRun("[connection to server lost]");
  };
});

stopBtn.addEventListener("click", () => {
  setStatus("failed", "Stopped");
  stopRun("[stopped by user]");
});
</script>
</body>
</html>
```

**Explanation:** `static/index.html` provides the complete zero-dependency dark-themed web interface, parsing flexible issue targets, subscribing to `/api/triage` via `EventSource`, classifying streamed log lines, supporting run cancellation, and rendering responsive summary cards.
8.11 Explanation of Coding Standards Followed

## 8.11 Explanation of Coding Standards Followed

- **Modularity & Single Responsibility:** Transport, CLI, agent loop, schemas, GitHub wrappers, caching, and pricing reside in dedicated, loosely coupled files.
- **Type Annotations & Dataclasses:** Function signatures and `AgentRun`/`ToolCall` dataclasses enforce clear data contracts.
- **Docstrings & Concise Comments:** Every module and public API documents purpose, arguments, and non-obvious behavior.
- **Defensive Error Handling:** JSON parse failures, API errors, and SSE cancellations are trapped gracefully without crashing.
- **Secret Hygiene:** API tokens stay isolated in `.env` via `python-dotenv` and are never exposed client-side.
8.12 Summary

## 8.12 Summary

This chapter documented the complete, verified source code of the project. Chapter 9 evaluates current limitations and outlines the future enhancement roadmap.

---

CHAPTER 9: PROJECT LIMITATIONS AND FUTURE SCOPE

# CHAPTER 9: PROJECT LIMITATIONS AND FUTURE SCOPE

9.1 Introduction

## 9.1 Introduction

Every software system makes deliberate architectural trade-offs between implementation clarity, speed, and enterprise scale. Understanding current boundaries provides a disciplined roadmap for evolving the **Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System** into a multi-tenant DevOps platform.
9.2 Project Limitations

## 9.2 Project Limitations

- **On-Demand Execution Only:** Runs must be triggered manually via the web dashboard or CLI rather than automatically upon GitHub `issues.opened` webhook events.
- **No Codebase or PR Diff Inspection:** Tools inspect issue metadata and labels, not repository source files, commit histories, or Pull Request diffs.
- **No Cross-Issue Semantic Duplicate Detection:** Evaluates one issue at a time without a vector database of historical issues to detect duplicates.
- **Local Flat-File Persistence:** `cache/llm/` and `logs/runs/` rely on local JSON files rather than a queryable SQL/NoSQL database.
- **Unbounded Disk Cache Growth:** `llm_cache.py` lacks automatic TTL expiration or LRU size eviction policies.
- **Static Pricing Dictionary:** Model rates in `src/pricing.py` require manual code updates when provider pricing changes.
- **Single-Operator Credential Model:** Relies on single `.env` tokens rather than multi-user GitHub OAuth and RBAC.
- **Fixed Iteration Ceiling:** `max_iterations = 6` reliably prevents loops, though unusually complex multi-recovery workflows could hit the cap.
9.3 Future Scope of the Project

## 9.3 Future Scope of the Project

- **Event-Driven GitHub Webhook Listener:** Add `POST /webhook/github` with `X-Hub-Signature-256` HMAC verification for autonomous zero-touch issue triage.
- **Pull Request Diff & Code Context Tools:** Extend `github_tools.py` with `get_pull_request_diff`, `list_changed_files`, and `search_repo_code` for automated PR reviews.
- **Vector Search for Duplicate Detection:** Index historical issues in FAISS or `pgvector` so the agent detects and links related/duplicate issues automatically.
- **Human-in-the-Loop (HITL) Approval Mode:** Provide a dry-run preview in `static/index.html` allowing maintainers to approve proposed labels and draft comments before mutation.
- **Multi-Provider LLM Routing & Failover:** Abstract `_call_llm()` to support Groq, Google Gemini, OpenAI, and local Ollama fallback seamlessly.
- **Relational / Time-Series Telemetry Database:** Persist `AgentRun` histories in SQLite or PostgreSQL for analytics dashboards (MTTT, label trends, cache hit ratios, monthly USD spend).
- **Cache TTL & Management Controls:** Add configurable cache TTL, LRU eviction, and UI cache-clearing controls.
- **Containerized Cloud Deployment & Batch Queue:** Package via Docker and Redis/RQ worker queues for scheduled multi-repository backlog grooming.
9.4 Conclusion

## 9.4 Conclusion

Because the codebase cleanly decouples tool schemas, external REST wrappers, caching, pricing, and SSE transport, each future enhancement can be layered incrementally without rewriting the core orchestration loop.

---

CHAPTER 10: REFERENCES

# CHAPTER 10: REFERENCES

10.1 Introduction

## 10.1 Introduction

This chapter lists the academic research papers, official framework and SDK documentation, engineering guides, tools, and source repository referenced throughout the design and development of this project.
10.2 Research Papers and Foundational Literature

## 10.2 Research Papers and Foundational Literature

1. Čubranić, D., & Murphy, G. C. (2004). *Automatic bug triage using text categorization.* Proceedings of SEKE, pp. 92–97.
2. Anvik, J., Hiew, L., & Murphy, G. C. (2006). *Who should fix this bug?* Proceedings of the 28th International Conference on Software Engineering (ICSE), ACM, pp. 361–370. https://doi.org/10.1145/1134285.1134336
3. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need.* Advances in Neural Information Processing Systems (NeurIPS), 30, pp. 5998–6008.
4. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing Reasoning and Acting in Language Models.* ICLR 2023. https://arxiv.org/abs/2210.03629
5. Schick, T., Dwivedi-Yu, J., Dessì, R., Raileanu, R., Lomeli, M., Zettlemoyer, L., Cancedda, N., & Scialom, T. (2023). *Toolformer: Language Models Can Teach Themselves to Use Tools.* NeurIPS 2023. https://arxiv.org/abs/2302.04761
10.3 Official Frameworks, SDKs, & API Documentation

## 10.3 Official Frameworks, SDKs, & API Documentation

6. FastAPI Official Documentation — https://fastapi.tiangolo.com/
7. Uvicorn ASGI Server Documentation — https://www.uvicorn.org/
8. Groq API & Python SDK Documentation — https://console.groq.com/docs/overview
9. PyGithub Documentation — https://pygithub.readthedocs.io/
10. GitHub REST API Documentation (Issues & Labels) — https://docs.github.com/en/rest/issues
11. Pydantic Official Documentation — https://docs.pydantic.dev/
12. Python 3 Official Documentation (`asyncio`, `dataclasses`, `hashlib`, `pathlib`) — https://docs.python.org/3/
13. MDN Web Docs — Server-Sent Events (`EventSource` API) — https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events
14. pytest Official Documentation — https://docs.pytest.org/
10.4 Technical Guides, Tools, & Project Repository

## 10.4 Technical Guides, Tools, & Project Repository

15. FastAPI StreamingResponse & Async Subprocess Guide — https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse
16. OpenAI / Structured Function Calling Engineering Patterns — https://platform.openai.com/docs/guides/function-calling
17. Visual Studio Code Documentation — https://code.visualstudio.com/docs
18. Git & GitHub Version Control Documentation — https://docs.github.com/
19. python-dotenv Documentation — https://pypi.org/project/python-dotenv/
20. Project Source Repository (`github-triage-agent`), Vivek Sharma (2026) — https://github.com/vivekcodespace-arch/github-triage-agent
10.5 Conclusion

## 10.5 Conclusion

The academic works, official API references, and engineering tools listed above formed the theoretical and practical foundation for the Autonomous Multi-Step AI GitHub Triage & Workflow Orchestration System.