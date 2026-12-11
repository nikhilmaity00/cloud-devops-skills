# Cloud & DevOps Skills Repository

> Curated, production-grade AI agent skills and runbooks for Cloud, DevOps, Site Reliability Engineering (SRE), Networking, and Infrastructure automation — trimmed and adapted from [ECC (Everything Claude Code)](https://github.com/affaan-m/ECC.git).

---

## Overview

Modern AI coding agents (such as **Google Antigravity**, **Claude Code**, and **Cursor**) excel when guided by deterministic runbooks, structured checklists, and deep domain context.

While the upstream ECC project contains nearly 300 general-purpose skills (spanning mobile, frontend, social media, ecommerce, legal, etc.), this repository isolates and refines the **149 core skills and 19 specialized agents** strictly relevant to:

- 🪪 **Identity & Access Management (IAM)** (AWS IAM, Cognito, Enterprise SSO/SCIM, Okta, Entra ID, AD, OAuth/OIDC, access reviews)
- 🐳 **Containers & Orchestration** (Docker, Kubernetes, lightweight clusters)
- 🚀 **CI/CD & Deployment Patterns** (Zero-downtime, blue-green, canary verification, release flow)
- 🔐 **Cloud & Infrastructure Security** (Zero Trust, Policy-as-Code, Vault/KMS/Secrets, CloudTrail/Audit Logs, CIS & K8s hardening)
- 🔍 **Security Auditing & Threat Assessment** (Cloudflare 6-phase audit, Trail of Bits CI/CD & diff review, STRIDE threat modeling, red-team validation)
- 🌐 **Networking, Systems & Homelab** (BGP, IOS/Cisco, SSH automation, WireGuard, Pi-hole, VLANs)
- 📈 **Observability, Reliability & SRE** (Grafana/SigNoz dashboards, p99 latency optimization, production audits)
- 🗄️ **Database & Persistence Ops** (PostgreSQL DBA, Redis distributed caching/locks, zero-downtime migrations)
- 🛡️ **Verification Gates** (Multi-stage test/lint/security verification loops, e2e smoke tests, gate runs)
- 🛠️ **Software Engineering & Safe Refactoring** (Investigate-first, bounded diffs, surgical patching, safe schema/code migrations)
- ⚡ **Token Optimization & LLM Efficiency** (Caveman terse modes, token sinks analysis, compressed context delegation)
- 🎨 **UI & Mobile Design Systems** (PulsarNav dark-theme design language, Material3 components, card layouts)
- 🐘 **Architecture Design & Multi-Agent Review** (Elephant-Goldfish Model context drafting, isolated adversarial Goldfish reviewers, codebase drift detection)
- 📄 **Documents, Office & Creative Artifacts** (Word, PDF, PowerPoint, Excel spreadsheets, algorithmic art, brand themes, co-authoring)

---

## Skill Catalog by Domain

### 1. Containers & Container Orchestration

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`docker-patterns`](skills/docker-patterns/SKILL.md) | Multi-stage Dockerfiles, Docker Compose stacks, container security, volume management, health checks. | Dockerfile creation, compose setup, container hardening |
| [`kubernetes-patterns`](skills/kubernetes-patterns/SKILL.md) | Production K8s manifests, probes, RBAC, HPA, PDBs, ConfigMaps/Secrets, and `kubectl` debugging. | K8s deployments, services, ingress, CrashLoopBackOff triage |
| [`uncloud`](skills/uncloud/SKILL.md) | Lightweight container cluster orchestration with Caddy ingress and static proxy routes. | Uncloud clusters, lightweight container hosting |

---

### 2. CI/CD & Deployment Strategies

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`deployment-patterns`](skills/deployment-patterns/SKILL.md) | Production deployment strategies: rolling, blue-green, canary, rollback plans, and health check probes. | CI/CD design, deploy strategy selection, zero-downtime rollout |
| [`canary-watch`](skills/canary-watch/SKILL.md) | Automated post-deployment smoke verification: HTTP endpoints, SSE streams, assets, and error spikes. | Post-deploy checks, release verification, smoke tests |
| [`github-ops`](skills/github-ops/SKILL.md) | Repository operations via GitHub CLI (`gh`): CI status monitoring, PR review pipelines, releases, issue triage. | GitHub Actions automation, PR lifecycle, release drafting |
| [`git-workflow`](skills/git-workflow/SKILL.md) | Git branching models, conventional commits, history cleanup, merge vs rebase, and conflict resolution. | Branch strategy, release tagging, squash/rebase workflows |
| [`using-git-worktrees`](skills/using-git-worktrees/SKILL.md) | Isolated git worktrees for parallel feature branches with clean test-baseline verification. | Feature isolation, parallel branches, clean workspace setup |
| [`finishing-a-development-branch`](skills/finishing-a-development-branch/SKILL.md) | Structured integration gate for completed branches: verify tests, choose merge/PR/keep/discard, clean up. | Branch completion, PR vs local merge, worktree cleanup |
| [`wizard`](skills/wizard/SKILL.md) | Generates interactive bash wizards with consistent terminal UX for manual setup, CI secrets, and cutovers. | Manual cloud setup, CI secret generation, migrations |

---

### 3. Cloud & Infrastructure Security

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`cloud-infrastructure-security`](skills/cloud-infrastructure-security/SKILL.md) | Cloud security checklist covering AWS, Cloudflare, IAM least-privilege, CI/CD secrets, and IaC reviews. | Cloud deployment audit, IAM permissions, secrets management |
| [`security-review`](skills/security-review/SKILL.md) | Comprehensive checklist for authn/authz, input sanitization, API endpoints, tokens, CORS, and TLS. | API security review, secret hygiene, security hardening |
| [`security-scan`](skills/security-scan/SKILL.md) | Scans agent configs and project workspaces for secret leaks, vulnerable dependencies, and misconfigurations. | Config security scan, prompt injection & secret leakage audit |
| [`safety-guard`](skills/safety-guard/SKILL.md) | Guardrails against destructive operations (`rm -rf`, `git push --force`, database drop, destructive cloud commands). | Destructive command interception, blast-radius mitigation |
| [`aws-security`](skills/aws-security/SKILL.md) | Official AWS Security posture & findings guidance: GuardDuty, Security Hub (OCSF/CSPM), Inspector, Macie, Detective, Security Lake. | AWS security posture, GuardDuty/Security Hub triage, Organizations policies |
| [`aws-well-architected-review`](skills/aws-well-architected-review/SKILL.md) | AWS Well-Architected Framework review and enforceable guardrails (SCPs, permissions boundaries, Config rules, `cfn-guard`). | Well-Architected review, pillar assessment, AWS guardrails |
| [`aws-secrets-manager`](skills/aws-secrets-manager/SKILL.md) | AWS Secrets Manager retrieval, `asm-exec` injection, secret rotation, and IAM-scoped access. | AWS secrets rotation, secure secret injection |
| [`hashicorp-vault`](skills/hashicorp-vault/SKILL.md) | HashiCorp Vault dynamic secrets, PKI/SSH engines, K8s/AWS/OIDC auth, policies, and auto-unseal. | Vault setup, dynamic credentials, PKI secrets engine |
| [`azure-keyvault`](skills/azure-keyvault/SKILL.md) | Azure Key Vault RBAC vs access policies, Managed Identity access, HSM keys, and private endpoints. | Azure Key Vault, Managed Identity secrets, key rotation |
| [`gcp-secret-manager`](skills/gcp-secret-manager/SKILL.md) | GCP Secret Manager IAM bindings, Workload Identity Federation, rotation, and CMEK. | GCP secrets, Workload Identity access |
| [`zero-trust`](skills/zero-trust/SKILL.md) | Zero-Trust architecture: identity-based access, micro-segmentation, continuous verification, mTLS, and workload identity. | Zero-trust design, mTLS, micro-segmentation |
| [`cloudflare-zero-trust`](skills/cloudflare-zero-trust/SKILL.md) | Cloudflare Access, Tunnel, Gateway, device posture checks, and IdP integration. | Cloudflare Zero Trust, Access policies, Tunnel setup |
| [`policy-as-code`](skills/policy-as-code/SKILL.md) | OPA/Rego, Kyverno, Conftest, and Terraform policy gates for automated compliance enforcement. | OPA Rego, Kyverno policies, IaC guardrails |
| [`aws-cloudtrail`](skills/aws-cloudtrail/SKILL.md) | AWS CloudTrail audit logging, IAM/STS event correlation, CloudTrail Lake queries, and tamper protection. | CloudTrail investigation, IAM event auditing |
| [`gcp-audit-logs`](skills/gcp-audit-logs/SKILL.md) | GCP Cloud Audit Logs (Admin Activity, Data Access, Policy Denied) and IAM monitoring sinks. | GCP audit logging, service account activity |
| [`azure-monitor-audit`](skills/azure-monitor-audit/SKILL.md) | Azure Activity Logs, Entra ID sign-in/audit logs, Diagnostic Settings, and KQL security queries. | Azure audit logs, Entra sign-in queries |
| [`kubernetes-hardening`](skills/kubernetes-hardening/SKILL.md) | Kubernetes security hardening: RBAC least privilege, Pod Security Standards, NetworkPolicies, and admission control. | K8s RBAC hardening, Pod Security Standards |
| [`cis-benchmarks`](skills/cis-benchmarks/SKILL.md) | CIS Benchmark hardening and compliance validation for cloud foundations, Kubernetes, and Linux hosts. | CIS hardening, baseline compliance checks |
| [`saas-security-posture`](skills/saas-security-posture/SKILL.md) | SaaS Security Posture Management (SSPM): OAuth app governance, third-party integrations, and shadow IT controls. | SSPM audit, SaaS OAuth permissions, posture checks |
| [`hunt-cloud-misconfig`](skills/hunt-cloud-misconfig/SKILL.md) | Cloud infrastructure misconfiguration hunting across AWS, Azure, and GCP (exposure, SSRF, IAM drift). | Cloud misconfiguration audit, metadata SSRF checks |

---

### 4. Networking, Homelab & Systems Automation

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`cisco-ios-patterns`](skills/cisco-ios-patterns/SKILL.md) | Cisco IOS/IOS-XE configuration hierarchy, wildcard masks, ACL placement, and safe change windows. | Cisco switch/router configuration, ACL rules |
| [`netmiko-ssh-automation`](skills/netmiko-ssh-automation/SKILL.md) | Safe Python Netmiko patterns for batch SSH automation, TextFSM parsing, guarded changes, and timeouts. | Network device automation, bulk SSH script execution |
| [`network-bgp-diagnostics`](skills/network-bgp-diagnostics/SKILL.md) | BGP neighbor state, route exchanges, prefix policies, AS path inspection, and routing flap diagnosis. | BGP troubleshooting, routing convergence issues |
| [`network-config-validation`](skills/network-config-validation/SKILL.md) | Pre-deployment config linting: duplicate IPs, subnet overlaps, stale references, and IOS security hygiene. | Router/switch pre-deploy validation, syntax checks |
| [`network-interface-health`](skills/network-interface-health/SKILL.md) | Diagnostic runbook for interface CRC errors, packet drops, duplex mismatches, and link flapping. | Network interface degradation, packet loss troubleshooting |
| [`homelab-network-readiness`](skills/homelab-network-readiness/SKILL.md) | Readiness verification for VLAN segmentation, local DNS sinkholing, and WireGuard remote access. | Homelab architecture review, network change checklist |
| [`homelab-network-setup`](skills/homelab-network-setup/SKILL.md) | Gateway, switch, AP, IP subnet ranges, DHCP reservations, and local DNS planning. | Home/lab subnet design, physical & logical network topology |
| [`homelab-pihole-dns`](skills/homelab-pihole-dns/SKILL.md) | Pi-hole DNS sinkhole installation, DNS-over-HTTPS (DoH), DHCP integration, and split-horizon records. | Pi-hole configuration, internal DNS troubleshooting |
| [`homelab-vlan-segmentation`](skills/homelab-vlan-segmentation/SKILL.md) | UniFi, pfSense/OPNsense, and MikroTik VLAN segmentation (IoT, Guest, Trusted, Management) + firewall rules. | Network isolation, inter-VLAN firewall rules |
| [`homelab-wireguard-vpn`](skills/homelab-wireguard-vpn/SKILL.md) | WireGuard VPN server/client setup, key generation, split vs full tunneling, and remote access. | Secure remote access, site-to-site VPN, peer configuration |
| [`flox-environments`](skills/flox-environments/SKILL.md) | Declarative, reproducible Nix-based developer environments and system toolchain management. | Hermetic dev environments, package pinning without root |
| [`terminal-ops`](skills/terminal-ops/SKILL.md) | Evidence-first terminal execution, CI failure debugging, environment verification, and log capture. | CI log inspection, bash troubleshooting, diagnostic runs |
| [`terminal-opener`](skills/terminal-opener/SKILL.md) | Reusable launcher plan for launching background processes in visible terminal windows. | Interactive debugging, persistent terminal execution |

---

### 5. Observability, Reliability & SRE

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`dashboard-builder`](skills/dashboard-builder/SKILL.md) | Builds actionable monitoring dashboards for Grafana and SigNoz that answer real operator questions. | Grafana dashboard design, metrics visualization, alerting |
| [`production-audit`](skills/production-audit/SKILL.md) | Local-evidence production readiness audit: failure modes, rollback readiness, and "what breaks in prod?". | Pre-launch review, post-merge audit, production sign-off |
| [`latency-critical-systems`](skills/latency-critical-systems/SKILL.md) | p99 tail latency optimization, connection pooling, cache stampede prevention, and latency budgets. | Performance bottlenecks, slow response times, connection leaks |
| [`enterprise-agent-ops`](skills/enterprise-agent-ops/SKILL.md) | Lifecycle controls (systemd, PM2, Docker), observability, kill switches, and rollout management for agent fleets. | Production daemon hosting, agent monitoring, health checks |
| [`error-handling`](skills/error-handling/SKILL.md) | Typed error hierarchies, circuit breakers, exponential backoff with jitter, and bulkhead isolation. | Service resiliency, retry storm mitigation, fault tolerance |

---

### 6. Database & Persistence Operations

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`database-migrations`](skills/database-migrations/SKILL.md) | Safe zero-downtime migrations: expand-contract column renames, concurrent index creation, batched backfills. | Schema migrations, zero-downtime DB changes, rollbacks |
| [`postgres-patterns`](skills/postgres-patterns/SKILL.md) | PostgreSQL optimization, indexing strategies, query plan analysis (`EXPLAIN ANALYZE`), and RLS security. | Slow Postgres queries, table indexing, connection pooling |
| [`redis-patterns`](skills/redis-patterns/SKILL.md) | Redis data structures, distributed locking (Redlock), token-bucket rate limiting, and cache expiration. | Distributed lock patterns, cache eviction, pub/sub queues |

---

### 7. Verification & Quality Gates

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`verification-loop`](skills/verification-loop/SKILL.md) | Six-phase verification pipeline: build, type check, lint, test coverage, security scan, and diff review. | Pre-commit/pre-merge validation, release gate enforcement |
| [`e2e-testing`](skills/e2e-testing/SKILL.md) | Playwright E2E testing patterns, Page Object Model, and flaky test mitigation for CI/CD pipelines. | CI end-to-end testing, browser automation smoke tests |
| [`automation-audit-ops`](skills/automation-audit-ops/SKILL.md) | Evidence-first inventory of background jobs, hooks, and connectors to identify overlaps or failures. | Cron job audit, automation cleanup, redundant job detection |
| [`verify-and-stop`](skills/verify-and-stop/SKILL.md) | Prove existing work meets acceptance conditions without expanding scope. | Last-mile proof, validation-only tasks, completion checks |
| [`tdd`](skills/tdd/SKILL.md) | Test-driven development loop: red-green-refactor at public seams, vertical tracer-bullet slices. | Test-driven dev, red-green loop, unit/integration testing |
| [`test-value`](skills/test-value/SKILL.md) | Audits test suites for real bug-catching value vs slow, flaky, redundant, or mock-heavy test bloat. | Test suite audit, flaky/slow test cleanup, high-signal tests |
| [`doubt-driven-development`](skills/doubt-driven-development/SKILL.md) | Fresh-context adversarial review gate that challenges non-trivial decisions before merging or trusting output. | Adversarial verification, assumption checking, high-risk changes |
| [`requesting-code-review`](skills/requesting-code-review/SKILL.md) | Pre-merge verification discipline: dispatch focused review before shipping major features or PRs. | Pre-merge review, task completion gate, PR verification |
| [`webapp-testing`](skills/webapp-testing/SKILL.md) | Toolkit for interacting with and testing local web applications using Playwright and server lifecycle helpers. | Local webapp testing, Playwright scripts, browser screenshots |

---

### 8. Software Engineering & Safe Refactoring

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`investigate-first`](skills/investigate-first/SKILL.md) | Diagnose ambiguous failures before editing with evidence-ranked hypotheses. | Root cause analysis, unknown failures, intermittent regressions |
| [`lean-build`](skills/lean-build/SKILL.md) | Build feature work with strict scope, repository reuse, and explicit stop conditions. | Feature slicing, minimal implementations, anti-overbuilding |
| [`migration`](skills/migration/SKILL.md) | Implement reversible compatibility-safe transitions with rollback proofs. | Schema/data transitions, API breaking changes, protocol migrations |
| [`safe-refactor`](skills/safe-refactor/SKILL.md) | Restructure code while preserving behavior through bracketed verification. | Code consolidation, modularization, extraction, debt cleanup |
| [`surgical-patch`](skills/surgical-patch/SKILL.md) | Fix bugs and small behavior changes at the narrowest responsible layer. | Narrow bug fixes, regression prevention, minimal diffs |
| [`codebase-design`](skills/codebase-design/SKILL.md) | Design deep modules with small interfaces, clean seams, and high caller leverage. | Architecture design, module interfaces, seam placement |
| [`grilling`](skills/grilling/SKILL.md) | Relentlessly stress-test plans and architectures using a branching design tree with recommended options. | `/grilling`, `/grill-me`, plan stress-testing, design review |
| [`grill-me`](skills/grill-me/SKILL.md) | A relentless interview to sharpen a plan, architecture, or design before implementation (alias to grilling). | `/grill-me`, plan interview, design stress-testing |
| [`project-blueprint`](skills/project-blueprint/SKILL.md) | Structured project initialization: plans and maintains the 6 core docs (PRD, ARCHITECTURE, RULES, DESIGN, TASKS, MEMORY). | Project planning, scaffolding docs, PRD, architecture, tasks |
| [`rust-anything`](skills/rust-anything/SKILL.md) | Port or migrate multi-language code/apps to Rust with behavior-recorded diffing & gates, or build new Rust CLIs spec-first. | New Rust CLIs/apps, hot-path optimization, TS/Python/Go/C migration to Rust |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Root-cause-first debugging protocol with defense-in-depth and condition-based waiting before proposing fixes. | Bug triage, flaky test debugging, root-cause tracing |
| [`executing-plans`](skills/executing-plans/SKILL.md) | Batch execution of written implementation plans with explicit verification checkpoints and review gates. | Plan execution, checkpointed delivery, spec implementation |
| [`writing-plans`](skills/writing-plans/SKILL.md) | Writes detailed, verifiable multi-step implementation plans before touching code. | Spec-to-plan breakdown, task sequencing, pre-code planning |
| [`receiving-code-review`](skills/receiving-code-review/SKILL.md) | Technical verification discipline when handling review comments—verify before agreeing or patching. | Code review response, feedback triage, technical rigor |
| [`improve-codebase-architecture`](skills/improve-codebase-architecture/SKILL.md) | Scans a codebase for deep-module refactoring opportunities with concrete seam proposals. | Architecture audit, module deepening, interface simplification |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Sharpens domain vocabulary, boundaries, glossaries, and ADRs for complex systems. | Domain vocabulary, bounded contexts, glossary & ADR authoring |
| [`code-simplification`](skills/code-simplification/SKILL.md) | Simplifies code for clarity and maintainability without changing external behavior. | Complexity reduction, readability cleanup, post-build polish |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for building production-grade MCP (Model Context Protocol) servers in Python or TypeScript. | Custom MCP server creation, tool design, MCP evaluation |
| [`academy-guide`](skills/academy-guide/SKILL.md) | Navigates Anthropic Academy courses, tracks, and training resources for Claude and the Claude API. | Anthropic Academy, learning paths, Claude training |
| [`claude-api`](skills/claude-api/SKILL.md) | Build applications with the Claude API and Anthropic SDKs across Python, TypeScript, and supported runtimes. | Anthropic SDK, Claude API integration, tool use, streaming |

---

### 9. Token Optimization & LLM Efficiency (Caveman Suite)

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`caveman`](skills/caveman/SKILL.md) | Terse caveman voice mode: answer first, fluff gone, preserving every technical fact. | `/caveman`, brevity mode, token reduction |
| [`cavecrew`](skills/cavecrew/SKILL.md) | Delegate to specialized subagents (`cavecrew-investigator`, `builder`, `reviewer`) with compressed context. | Background subagents, large repo search without context bloat |
| [`caveman-commit`](skills/caveman-commit/SKILL.md) | Generates crisp Conventional Commits messages compressed strictly to intent. | `/commit`, `/caveman-commit`, commit message drafting |
| [`caveman-compress`](skills/caveman-compress/SKILL.md) | Compresses memory files (`CLAUDE.md`, todo lists) into caveman format to save tokens. | `/caveman-compress`, context trimming |
| [`caveman-discover`](skills/caveman-discover/SKILL.md) | Identifies and labels all LLM workflows across the repo to break down model spend. | Workflow discovery, LLM cost attribution |
| [`caveman-evidence-review`](skills/caveman-evidence-review/SKILL.md) | Read-only review of Caveman Cloud metrics: spend, Cave Score, traces, latency, and savings. | Spend review, token telemetry audit |
| [`caveman-explore`](skills/caveman-explore/SKILL.md) | Read-only repo explorer returning only `path:line` citations to protect context window. | Cold-start codebase exploration, symbol search |
| [`caveman-help`](skills/caveman-help/SKILL.md) | Quick-reference card for caveman commands, shortcuts, and modes. | `/caveman-help`, caveman command reference |
| [`caveman-learn`](skills/caveman-learn/SKILL.md) | Identifies ranked token sinks and applies cost-saving optimizations with consent. | Token sink trimming, context offloading |
| [`caveman-manage`](skills/caveman-manage/SKILL.md) | Inspects Caveman experiment lifecycles and manages safe rollouts and promotions. | Experiment lifecycle, rollout gates |
| [`caveman-optimize`](skills/caveman-optimize/SKILL.md) | Converts optimization observations into candidate evaluations against baselines. | Prompt optimization, eval pairing |
| [`caveman-review`](skills/caveman-review/SKILL.md) | Highly compressed code review — one line per finding with location, issue, and fix. | `/caveman-review`, PR diff review |
| [`caveman-setup`](skills/caveman-setup/SKILL.md) | Wires repository requests through the Caveman gateway for zero-change observability. | LLM spend observability, gateway configuration |
| [`caveman-stats`](skills/caveman-stats/SKILL.md) | Displays session token usage, cache read metrics, and mode attribution. | `/caveman-stats`, token usage inspection |
| [`megacave`](skills/megacave/SKILL.md) | Classical Chinese (文言文) ultra-compact register for maximum screen brevity. | `/megacave`, `/caveman wenyan` |
| [`ultracave`](skills/ultracave/SKILL.md) | Maximum compression mode: fragments, single words, zero redundant facts. | `/ultracave`, `/caveman ultra` |
| [`writing-for-agents`](skills/writing-for-agents/SKILL.md) | Authoring runbook for agent skills: context pointers, progressive disclosure, and completion criteria. | Writing skills, custom instructions, agent optimization |
| [`ponytail`](skills/ponytail/SKILL.md) | Lazy senior dev mode: solves the whole problem with the minimum new code and zero over-engineering. | Minimal code, anti-bloat, YAGNI discipline |
| [`ponytail-review`](skills/ponytail-review/SKILL.md) | Concise, high-signal quality review checking logic, edge cases, and unnecessary complexity. | Code quality review, bloat detection, diff audit |
| [`context-engineering`](skills/context-engineering/SKILL.md) | Optimizes agent context setup, tool outputs, and session structure when quality degrades. | Context bloat, session hygiene, agent-first CLI design |
| [`handoff`](skills/handoff/SKILL.md) | Compacts the current session into a crisp handoff document so a fresh agent picks up seamlessly. | Context handoff, session continuation, multi-turn reset |
| [`skill-creator`](skills/skill-creator/SKILL.md) | End-to-end skill authoring, evaluation, and benchmark measurement workflow. | Creating skills, testing skill triggers, skill optimization |
| [`humanizer`](skills/humanizer/SKILL.md) | Strips AI-generated writing tells from prose, docs, and commit summaries without altering meaning. | Humanizing docs, removing AI prose patterns, clean writing |
| [`discernment-nudge`](skills/discernment-nudge/SKILL.md) | Appends brief, targeted verification questions after substantive advice or drafts to surface assumptions and missing context. | Decision reflection, assumption check, critical review |

---

### 10. UI & Mobile Design Systems

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`pulsarnav-ui`](skills/pulsarnav-ui/SKILL.md) | PulsarNav dark-theme Android UI design system: card-based layouts, ViewBinding, Material3, and clean telemetry UI. | Android UI design, dark-theme layout, PulsarNav styling |
| [`prototype`](skills/prototype/SKILL.md) | Rapid throwaway prototyping: 3 switchable UI variants on one route or interactive logic state-machine player. | UI prototyping, layout exploration, state machine verification |
| [`open-design-agent-kit`](skills/open-design-agent-kit/SKILL.md) | Comprehensive design agent toolkit: UI/UX architecture, layout prototyping, mobile/web design systems, and token generation. | App design, UI styling, frontend components, design systems |
| [`unslop-ui`](skills/unslop-ui/SKILL.md) | Strip AI-generated UI copy, decorative chrome (eyebrows, badges, dots, edge stripes) and chart clutter from web pages, apps, and dashboards. | UI cleanup, humanize UI copy, strip AI aesthetics, declutter dashboard |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing interface. | Frontend aesthetics, typography, layout design, UI polish |
| [`web-artifacts-builder`](skills/web-artifacts-builder/SKILL.md) | Suite of tools for creating elaborate, multi-component HTML artifacts using React, Tailwind CSS, and shadcn/ui. | Multi-component HTML artifacts, React/Tailwind bundling |

---

### 11. Architecture Design & Multi-Agent Review (Elephant-Goldfish Model / EGM)

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`egm-bootstrap`](skills/egm-bootstrap/SKILL.md) | Bootstrap directory README.md files across a repository subtree with strict architectural contracts. | `/egm-bootstrap`, generate directory READMEs, codebase contracts |
| [`egm-brainstorm`](skills/egm-brainstorm/SKILL.md) | Multi-lens ideation turning half-baked concepts into structured hypotheses with clarifying questions. | `/egm-brainstorm`, feature ideation, design exploration |
| [`egm-draft`](skills/egm-draft/SKILL.md) | Section-by-section technical design document drafting from brainstorming briefs or notes. | `/egm-draft`, design document authoring, specification drafting |
| [`egm-drift-report`](skills/egm-drift-report/SKILL.md) | Drift detection comparing design specifications and directory READMEs against live code. | `/egm-drift-report`, architecture drift audit, spec-code mismatch |
| [`egm-resolve`](skills/egm-resolve/SKILL.md) | Ingests flat deficiency reports from concurrent Goldfish reviewers and applies automated fixes. | `/egm-resolve`, apply reviewer fixes, resolve design feedback |
| [`egm-review`](skills/egm-review/SKILL.md) | Orchestrates the 5-phase EGM Goldfish Review Protocol for design documents and technical plans. | `/egm-review`, design document review, plan stress-testing |
| [`egm-review-loop`](skills/egm-review-loop/SKILL.md) | Automated multi-agent review loop auditing documents against qualitative standards and structural templates. | `/egm-review-loop`, document audit, template compliance |
| [`subagent-driven-development`](skills/subagent-driven-development/SKILL.md) | Executes multi-task plans by dispatching fresh subagents per task with two-stage spec and code quality reviews. | Parallel/subagent task execution, two-stage review loops |
| [`dispatching-parallel-agents`](skills/dispatching-parallel-agents/SKILL.md) | Coordinates concurrent subagents across 2+ independent tasks without shared state conflicts. | Parallel agent fan-out, independent bug/task investigation |
| [`graphify`](skills/graphify/SKILL.md) | Turns codebases, docs, SQL schemas, and configs into a queryable knowledge graph (`GRAPH_REPORT.md` + GraphRAG). | `/graphify`, codebase knowledge graph, architecture mapping |

---

### 12. Identity & Access Management (IAM)

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`aws-iam`](skills/aws-iam/SKILL.md) | Official AWS IAM engineering & pitfall guardrails: condition operator safety, confused deputy protection, STS limits, and policy generation. | AWS IAM roles, trust policies, least-privilege policies, SCPs |
| [`aws-auth`](skills/aws-auth/SKILL.md) | Amazon Cognito user/identity pools, OAuth 2.0/OIDC (PKCE), SAML federation, passkeys, and token lifecycle. | Cognito auth, OAuth/OIDC flows, federation, API Gateway authz |
| [`identity-access-management`](skills/identity-access-management/SKILL.md) | Enterprise SSO (SAML/OIDC), SCIM provisioning, MFA enforcement, and access governance across Okta, Google Workspace, and Entra ID. | Enterprise SSO, SCIM lifecycle, Okta/Entra/Workspace IAM |
| [`saas-authorization`](skills/saas-authorization/SKILL.md) | Multi-tenant SaaS authorization architecture: RBAC/ABAC, tenant isolation, API tokens, and webhook boundaries. | SaaS authz, multi-tenant RBAC, permission boundaries |
| [`access-review`](skills/access-review/SKILL.md) | Periodic IAM access reviews and recertification workflows across AWS IAM, GitHub, and Okta for SOC 2 / ISO 27001. | Quarterly access review, stale credentials, recertification |
| [`cloud-iam-deep`](skills/cloud-iam-deep/SKILL.md) | Multi-cloud IAM privilege escalation and attack-path validation across AWS, Azure, and GCP. | Cloud IAM attack paths, `PassRole` escalation, cross-account audit |
| [`m365-entra-attack`](skills/m365-entra-attack/SKILL.md) | Microsoft 365 / Entra ID security assessment: Conditional Access gaps, OAuth app consent abuse, and hybrid identity paths. | Entra ID assessment, Conditional Access review, Azure AD security |
| [`okta-attack`](skills/okta-attack/SKILL.md) | Okta-as-IdP security assessment: SAML/SSO flaws, API token scope abuse, MFA recovery, and SCIM gaps. | Okta security review, IdP assessment, SAML assertion audit |
| [`active-directory-attacks`](skills/active-directory-attacks/SKILL.md) | Active Directory attack-path and configuration assessment (BloodHound, Kerberos, ADCS escalation, and mitigations). | Active Directory audit, BloodHound paths, ADCS hardening |
| [`hunt-oauth`](skills/hunt-oauth/SKILL.md) | OAuth 2.0 / OIDC vulnerability hunting (`redirect_uri` bypass, state/PKCE flaws, token leakage, scope escalation). | OAuth audit, OIDC security testing, token leak checks |
| [`hunt-auth-bypass`](skills/hunt-auth-bypass/SKILL.md) | Authentication and session boundary bypass validation (JWT flaws, SAML/SSO bugs, IDOR/BOLA, MFA bypass). | Auth bypass audit, JWT validation, session boundary check |

---

### 13. Security Auditing & Threat Assessment

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`security-audit`](skills/security-audit/SKILL.md) | Cloudflare's MIT 6-phase evidence-first security audit workflow with independent candidate validation and Markdown/JSON reporting. | Full codebase security audit, cloud/auth review, pen-test prep |
| [`agentic-actions-auditor`](skills/agentic-actions-auditor/SKILL.md) | Trail of Bits static security analyzer for GitHub Actions and AI agent CI/CD workflows (prompt/env injection, OIDC permissions). | GitHub Actions security, CI/CD agent audit, workflow review |
| [`fix-review`](skills/fix-review/SKILL.md) | Trail of Bits verification workflow ensuring remediation commits fully resolve audit findings without regressions. | Fix commit verification, remediation validation |
| [`differential-review`](skills/differential-review/SKILL.md) | Trail of Bits security-focused PR and diff review methodology (adversarial checks, blast radius, pattern matching). | Security PR review, differential security audit |
| [`supply-chain-risk-auditor`](skills/supply-chain-risk-auditor/SKILL.md) | Trail of Bits supply-chain risk auditor inspecting dependencies, build scripts, and third-party packages. | Supply-chain audit, dependency risk, build script review |
| [`007`](skills/007/SKILL.md) | Comprehensive Red/Blue team security audit, STRIDE/PASTA threat modeling, OWASP checks, and infrastructure hardening playbook. | Full security review, STRIDE/PASTA, OWASP checklists |
| [`threat-modeling`](skills/threat-modeling/SKILL.md) | Structured cloud and application threat modeling (STRIDE, data flow diagrams, trust boundaries, and mitigations). | Threat model, trust boundary analysis, architecture risk |

---

### 14. Documents, Office & Creative Artifacts

| Skill | Description | Key Triggers |
| :--- | :--- | :--- |
| [`algorithmic-art`](skills/algorithmic-art/SKILL.md) | Creating algorithmic and generative art using p5.js with seeded randomness and interactive parameter exploration. | Generative art, p5.js, flow fields, particle systems |
| [`brand-guidelines`](skills/brand-guidelines/SKILL.md) | Applies Anthropic's official brand colors and typography to artifacts, slides, and documents. | Anthropic branding, official palette, corporate styling |
| [`canvas-design`](skills/canvas-design/SKILL.md) | Creates visual art and poster/editorial layouts in `.png` and `.pdf` using structured design philosophy. | Visual posters, PNG/PDF design, editorial canvas |
| [`doc-coauthoring`](skills/doc-coauthoring/SKILL.md) | Structured three-stage workflow for co-authoring documentation, proposals, technical specs, and decision docs. | Technical specs, RFCs, proposals, collaborative doc drafting |
| [`docx`](skills/docx/SKILL.md) | Create, read, edit, and manipulate Word documents (`.docx`) with formatting, tables, tracked changes, and templates. | Word documents, `.docx` creation/editing, reports |
| [`internal-comms`](skills/internal-comms/SKILL.md) | Resources and templates for writing internal communications: status reports, leadership updates, newsletters, and FAQs. | 3P updates, company newsletters, incident/project updates |
| [`pdf`](skills/pdf/SKILL.md) | Read, extract text/tables, create, merge, split, watermark, and fill forms in PDF files. | PDF extraction, PDF generation, form filling, merging |
| [`pptx`](skills/pptx/SKILL.md) | Create, read, edit, and convert PowerPoint presentations (`.pptx` / `.potx`) with slide layouts and visual checks. | Slide decks, `.pptx` generation, presentation editing |
| [`slack-gif-creator`](skills/slack-gif-creator/SKILL.md) | Knowledge and validation utilities for creating animated GIFs optimized for Slack size and dimension limits. | Slack GIFs, animated emoji, custom reaction GIFs |
| [`theme-factory`](skills/theme-factory/SKILL.md) | Toolkit for styling artifacts (slides, docs, reports, HTML landing pages) with curated or custom themes. | Artifact theming, color/font presets, slide/doc styling |
| [`xlsx`](skills/xlsx/SKILL.md) | Create, read, edit, clean, and recalculate Excel spreadsheets (`.xlsx`, `.xlsm`, `.csv`, `.tsv`) with `openpyxl` and `pandas`. | Spreadsheets, `.xlsx` creation/editing, formula recalculation |

---

## Included DevOps Specialist Agents

Located in [`agents/`](agents/):

1. **`network-architect.md`**: Designs enterprise and homelab network topologies, IP addressing, and routing architectures.
2. **`network-config-reviewer.md`**: Reviews router, switch, and firewall configurations for security and performance anti-patterns.
3. **`network-troubleshooter.md`**: Diagnoses BGP drops, packet loss, interface errors, and connectivity failures.
4. **`homelab-architect.md`**: Guides homelab server setups, hypervisors, storage pools (ZFS), and network isolation.
5. **`database-reviewer.md`**: Reviews SQL schemas, migration safety, indexing strategies, and connection pooling.
6. **`security-reviewer.md`**: Audits authn/authz logic, secrets, OWASP compliance, and cloud permissions.
7. **`performance-optimizer.md`**: Investigates p99 latencies, CPU/memory profiles, and cache hit rates.
8. **`build-error-resolver.md`**: Analyzes compiler, dependency, and linker errors in CI pipelines.
9. **`e2e-runner.md`**: Orchestrates end-to-end smoke test execution and artifact collection.
10. **`bootstrap_orchestrator.md`** (`egm-bootstrap-orchestrator`): Orchestrates directory README documentation and partitions repository subtrees.
11. **`codebase_details.md`** (`egm-codebase-details`): Pedantic technical auditor verifying documentation against codebase implementation.
12. **`comprehension.md`** (`egm-comprehension`): Naive reader persona auditing documents with zero assumed institutional knowledge.
13. **`design_critic.md`** (`egm-design`): Hostile design critic focused on system architecture, scalability, infrastructure economics, and unmitigated risks.
14. **`implementation_readiness.md`** (`egm-implementation-readiness`): Pragmatic tech lead verifying implementation plans contain unambiguous execution instructions.
15. **`inventive_catalyst.md`** (`egm-inventive-catalyst`): Problem-solving persona applying TRIZ principles to eliminate system-level contradictions without compromise.
16. **`structural.md`** (`egm-structural`): Layout validator focused on symmetry, heading hierarchy, formatting, and template compliance.
17. **`style.md`** (`egm-style`): Technical copy editor focused on clarity, precision, brevity, objective framing, and removing fluff.
18. **`synthesizer.md`** (`egm-synthesizer`): Intermediate compiler and aggregator coordinating parallel Goldfish reviewers and compiling deliverable reports.
19. **`zoom_out.md`** (`egm-zoom-out`): Skeptical architect persona focused on high-altitude simplicity, minimalism, YAGNI, and codebase reuse.

---

## Installation & Usage

### Option 1: Use with Google Antigravity (AGY)

#### Workspace-Level (Project Specific)
Symlink or copy the `skills/` folder into your project's `.agents/skills` directory:

```bash
mkdir -p /path/to/my-project/.agents
ln -s /home/nikhil/Projects/cloud-devops-skills/skills /path/to/my-project/.agents/skills
```

#### Global-Level (All Projects on Machine)
To make all Cloud & DevOps skills available globally across all projects in Antigravity:

```bash
mkdir -p ~/.gemini/antigravity-cli/skills
cp -r /home/nikhil/Projects/cloud-devops-skills/skills/* ~/.gemini/antigravity-cli/skills/
```

### Option 2: Use with Claude Code

#### Workspace-Level
```bash
mkdir -p /path/to/my-project/.claude
ln -s /home/nikhil/Projects/cloud-devops-skills/skills /path/to/my-project/.claude/skills
```

#### Global-Level
```bash
mkdir -p ~/.claude/skills
cp -r /home/nikhil/Projects/cloud-devops-skills/skills/* ~/.claude/skills/
```

### Using the Automated Installer

You can also run the bundled installer script:

```bash
cd /home/nikhil/Projects/cloud-devops-skills
./install.sh --target antigravity --scope global
# or
./install.sh --target claude --scope global
```

---

## Suggested Improvements & Roadmap

The original ECC repository provided a great starting catalog for networking and deployment, but several critical Cloud & DevOps disciplines were missing. The following extensions are recommended for development:

1. 🏗️ **Terraform & OpenTofu (IaC) Skill**:
   - Module structures, remote state locking (S3/DynamoDB), tfvars management, plan drift detection, and `tflint`/`checkov` integration.
2. ☁️ **AWS Well-Architected / GCP Cloud Native Skill**:
   - VPC peering/Transit Gateway, ECS/Fargate deployment patterns, S3 lifecycle rules, IAM roles for service accounts (IRSA), CloudFront caching.
3. 📊 **OpenTelemetry & Prometheus Instrumentation Skill**:
   - Trace context propagation, RED/USE metrics collection, Prometheus alert rules, Grafana Loki log aggregation.
4. 🐧 **Linux Kernel & SRE Performance Troubleshooting**:
   - `sysctl` kernel network tuning, systemd unit design, journald log rotation, eBPF inspection, disk I/O scheduling.
5. 📜 **Ansible & Configuration Management**:
   - Idempotent playbooks, inventory management, Ansible Vault secrets, and CI linting (`ansible-lint`).
