# Cloud & DevOps Skills Repository

> Curated, production-grade AI agent skills and runbooks for Cloud, DevOps, Site Reliability Engineering (SRE), Networking, and Infrastructure automation — trimmed and adapted from [ECC (Everything Claude Code)](https://github.com/affaan-m/ECC.git), [anthropics/skills](https://github.com/anthropics/skills), [gstack](https://github.com/garrytan/gstack.git), [pstack](https://github.com/cursor/plugins/tree/main/pstack), and [mattpocock/skills](https://github.com/mattpocock/skills.git).

---

## Overview

Modern AI coding agents (such as **Google Antigravity**, **Claude Code**, and **Cursor**) excel when guided by deterministic runbooks, structured checklists, and deep domain context.

While the upstream ECC project contains nearly 300 general-purpose skills (spanning mobile, frontend, social media, ecommerce, legal, etc.), this repository isolates and refines the **303 core skills and 21 specialized agents** strictly relevant to:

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
- 🧭 **Product Planning, Specs & Workflows** (`gstack` office-hours/autoplan/ship, `pstack` poteto-mode playbooks, `mattpocock` spec-to-tickets & wayfinder)
- 🌐 **Browser & QA Automation** (Headless/headed browser driving, scraping, cookie import, and skill capture)
- ✍️ **Writing, Docs & Skill Authoring** (Diataxis docs, diagrams, PDF generation, unslop prose, and skill engineering)
- 📐 **Engineering Principles (`pstack`)** (24 foundational engineering rigor principles)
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
| [`powershell-expert`](skills/powershell-expert/SKILL.md) | Develop PowerShell scripts, tools, modules, and GUIs (WinForms/WPF) following Microsoft best practices and PowerShell Gallery conventions. | PowerShell scripting, cmdlet/module design, WinForms/WPF GUIs |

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

## Ingested Engineering Suites (`gstack`, `pstack`, `mattpocock/skills`)

> Conflicts resolved with newer-skill precedence: `gstack/retro` over `mattpocock/retro`; `mattpocock/tdd` over `pstack/tdd` and older local `tdd`; `mattpocock/teach` over `pstack/teach`; `mattpocock` updates applied to `grilling`, `prototype`, and `wizard`.

### Containers & Orchestration — Ingested (1)

| Skill | Description |
| :--- | :--- |
| [`ubicloud`](skills/ubicloud/SKILL.md) | Run a suite, build or eval on an ephemeral 4-vCPU Ubicloud VM with reaper and watchdog. Use for: run on ubicloud, ubicloud vm, remote test run. (gstack) |

### CI/CD & Deployment Strategies — Ingested (9)

| Skill | Description |
| :--- | :--- |
| [`ci-audit`](skills/ci-audit/SKILL.md) | Audit GitHub Actions speed, critical path, runner spend, cache, concurrency, and VM defaults. Use for: ci audit, ci speed, why is ci slow. (gstack) |
| [`git-guardrails-claude-code`](skills/git-guardrails-claude-code/SKILL.md) | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git ... |
| [`gstack-ship`](skills/gstack-ship/SKILL.md) | Ship it: merge the base, run tests, review the diff, bump VERSION and CHANGELOG, push and create a PR. Use for: ship it, create a pr, push to main. (gstack) |
| [`land-and-deploy`](skills/land-and-deploy/SKILL.md) | Land and deploy workflow. Use for: merge and deploy, land the pr, ship to production. (gstack) |
| [`landing-report`](skills/landing-report/SKILL.md) | Read-only queue dashboard for workspace-aware ship. Use for: landing report, version queue, ship queue. (gstack) |
| [`modernize`](skills/modernize/SKILL.md) | Bring an aging PR onto its current base and decide: MODERNIZE, REWORK or CLOSE. Use for: modernize this pr, rebase this old pr. (gstack) |
| [`pr`](skills/pr/SKILL.md) | Use when writing a PR body. |
| [`setup-deploy`](skills/setup-deploy/SKILL.md) | Configure deployment settings for /land-and-deploy. Use for: configure deploy, setup deployment. (gstack) |
| [`setup-pre-commit`](skills/setup-pre-commit/SKILL.md) | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/... |

### Cloud & Infrastructure Security — Ingested (4)

| Skill | Description |
| :--- | :--- |
| [`careful`](skills/careful/SKILL.md) | Safety guardrails for destructive commands (not for general coding cautions). Use for: careful mode, warn before destructive, safety mode. (gstack) |
| [`freeze`](skills/freeze/SKILL.md) | Restrict file edits to a specific directory for the session. Use for: freeze edits to directory, lock editing scope. (gstack) |
| [`guard`](skills/guard/SKILL.md) | Full safety mode: destructive command warnings + directory-scoped edits. Use for: full safety mode, guard against mistakes. (gstack) |
| [`unfreeze`](skills/unfreeze/SKILL.md) | Clear the freeze boundary set by /freeze, allowing edits to all directories again. Use for: unfreeze edits, unlock all directories. (gstack) |

### Observability, Reliability & SRE — Ingested (2)

| Skill | Description |
| :--- | :--- |
| [`canary`](skills/canary/SKILL.md) | Post-deploy canary monitoring. Use for: monitor after deploy, canary check. (gstack) |
| [`devex-review`](skills/devex-review/SKILL.md) | Live developer experience audit. Use for: live dx audit, test developer experience. (gstack) |

### Verification & Testing Gates — Ingested (16)

| Skill | Description |
| :--- | :--- |
| [`benchmark`](skills/benchmark/SKILL.md) | Web performance regression detection. Use for: web performance benchmark, check page speed. (gstack) |
| [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it. Use when you run a benchmark or report a speedup or regression you meas... |
| [`benchmark-models`](skills/benchmark-models/SKILL.md) | Cross-model benchmark for gstack skills. Use for: cross model benchmark, compare claude gpt gemini. (gstack) |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. Use for 'blast radius of X', 'what could this ... |
| [`build-check`](skills/build-check/SKILL.md) | Use when coding: run the checks and tests /gstack-ship picks until green. Use for: run the checks, make the tests pass, make it green. (gstack) |
| [`create-formal-verification-skill`](skills/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. Use for /create-formal-verification-skill, "... |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use for /create-verification-skill, "make a control skill for this repo", or when a project ... |
| [`digital-twin`](skills/digital-twin/SKILL.md) | Use when testing or verifying external APIs, webhooks, OAuth, billing, email, multi-service workers without live keys or mocks. Use for: digital twin. (gstack) |
| [`eval-plan`](skills/eval-plan/SKILL.md) | Preregister a paid eval (bars, arms, decoys, stop rules), dry-run it at zero cost, then run a three-item priced pilot whose spend table gates approval. (gstack) |
| [`interrogate`](skills/interrogate/SKILL.md) | Use for "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart". Adversaries try to break a change or design, and only findings pr... |
| [`maintain-formal-verification-skill`](skills/maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code, update the model, harness, or properties to describe the code as it is now, rerun, ... |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of proven corrections. Use for /maintain-veri... |
| [`qa`](skills/qa/SKILL.md) | Use when you test the site, API, CLI, background jobs, workers, or webhooks and fix bugs (for report-only without edits, use /qa-only). (gstack) |
| [`qa-only`](skills/qa-only/SKILL.md) | Report browser/API/CLI/job/worker/webhook bugs without editing code (to fix bugs, use /qa). Use for: qa report only, just report bugs. (gstack) |
| [`statechart`](skills/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. Report shortest bug paths for TLA+, and plain-English lemma graphs, proof trees, gaps, failing steps, native code, and custom axioms for Lean 4. Us... |
| [`test-audit`](skills/test-audit/SKILL.md) | Find low-value or duplicate tests and the test-only code they keep alive. Report-only unless you approve a batch. Use for: audit the test suite. (gstack) |

### Software Engineering & Safe Refactoring — Ingested (16)

| Skill | Description |
| :--- | :--- |
| [`architect`](skills/architect/SKILL.md) | Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would loc... |
| [`code-review`](skills/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating ... |
| [`correct`](skills/correct/SKILL.md) | Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last. Prove each check fails on... |
| [`deslop-shared-libs`](skills/deslop-shared-libs/SKILL.md) | Find duplicated utilities and deduplicate shared code in recent work (report-only). Use for: find code worth sharing. (gstack) |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. |
| [`health`](skills/health/SKILL.md) | Code quality dashboard: wraps typecheck, lint, tests, and dead-code checks into a weighted 0-10 score over time. Use for: code health check. (gstack) |
| [`implement`](skills/implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. |
| [`implement-spec`](skills/implement-spec/SKILL.md) | Implement the result of /to-spec and /to-tickets in code. |
| [`migrate-to-shoehorn`](skills/migrate-to-shoehorn/SKILL.md) | Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data. |
| [`no-comments`](skills/no-comments/SKILL.md) | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. |
| [`port`](skills/port/SKILL.md) | Plan capped migration slices, track trunk drift, verify base syncs, and run isolated mutation audits for large rewrites. Use for /port. (gstack) |
| [`research`](skills/research/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated t... |
| [`retro`](skills/retro/SKILL.md) | Weekly engineering retrospective. Use for: weekly retro, what did we ship. (gstack) |
| [`review`](skills/review/SKILL.md) | Use when you review a diff before it lands: local changes, a branch or a PR. Use for: review my changes, look over my diff, review this pr. (gstack) |
| [`setup-ts-deep-modules`](skills/setup-ts-deep-modules/SKILL.md) | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. User-invoked. |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | TypeScript best practices. Use when reading or editing any .ts or .tsx file. |

### UI & Mobile Design Systems — Ingested (12)

| Skill | Description |
| :--- | :--- |
| [`design-consultation`](skills/design-consultation/SKILL.md) | Design consultation: researches your space, proposes a complete design system, and previews fonts and colors. Use for: design system, create a brand. (gstack) |
| [`design-html`](skills/design-html/SKILL.md) | Design finalization: generates production-quality Pretext-native HTML/CSS. Use for: build the design, code the mockup, make design real. (gstack) |
| [`design-motion`](skills/design-motion/SKILL.md) | Design motion: animate UI in code, or loop an approved design as MP4/GIF. Use for: animate this component, animate this design. (gstack) |
| [`design-review`](skills/design-review/SKILL.md) | Designer's eye QA: fixes live visual/spacing issues; --build checks UI while you build it (for plans, use /plan-design-review; not 1-line tweaks). (gstack) |
| [`design-shotgun`](skills/design-shotgun/SKILL.md) | Design shotgun: generate AI design variants, open a comparison board, get feedback, iterate. Use for: explore design variants, build working versions. (gstack) |
| [`design-taste`](skills/design-taste/SKILL.md) | Measure a URL or image into a taste specimen canvas with verified tokens and DESIGN.md. (gstack) |
| [`ios-clean`](skills/ios-clean/SKILL.md) | Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS app. Use for: clean the ios debug bridge, remove debugbridge. (gstack) |
| [`ios-design-review`](skills/ios-design-review/SKILL.md) | Visual design audit for iOS apps on real hardware. Use for: review the ios design, audit the iphone app visuals. (gstack) |
| [`ios-fix`](skills/ios-fix/SKILL.md) | Autonomous iOS bug fixer. Use for: fix this ios bug, patch the iphone app. (gstack) |
| [`ios-qa`](skills/ios-qa/SKILL.md) | Live-device iOS QA for SwiftUI apps. Use for: ios qa, test the iphone app, test the ipad app. (gstack) |
| [`ios-sync`](skills/ios-sync/SKILL.md) | Regenerate the iOS debug bridge against the latest upstream gstack templates. Use for: resync the ios debug bridge, regenerate ios accessors. (gstack) |
| [`make-bot-ui`](skills/make-bot-ui/SKILL.md) | Use when building a custom UI (page, dashboard, buttons) that should wake a Grok Bot over a webhook, when the user must provide a webhook sender key, or when exposing that UI on Tailscale. |

### Architecture Design & Multi-Agent Review — Ingested (12)

| Skill | Description |
| :--- | :--- |
| [`arena`](skills/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lo... |
| [`captain`](skills/captain/SKILL.md) | Control a crew of coding agents (/crew): lanes send READY; controller merges trains, keeps the digest, and fixes flakes. Use for: captain, crew. (gstack) |
| [`chief-of-staff`](skills/chief-of-staff/SKILL.md) | Delegate the work to fresh subagents and remember what it taught you in a dated wiki, so the next session picks up the thread. |
| [`claude-handoff`](skills/claude-handoff/SKILL.md) | Hand the current conversation off to a fresh background agent that picks up the work immediately. |
| [`codex`](skills/codex/SKILL.md) | OpenAI Codex CLI wrapper: three modes. Use for: codex review, second opinion, outside voice challenge. (gstack) |
| [`context-restore`](skills/context-restore/SKILL.md) | Restore working context from /context-save. Use for: resume where i left off, restore context, where was i. (gstack) |
| [`context-save`](skills/context-save/SKILL.md) | Save working context. Use for: save progress, save state, save my work, context save. (gstack) |
| [`learn`](skills/learn/SKILL.md) | Manage project learnings. Use for: show learnings, learn my taste. (gstack) |
| [`runaway-stopper`](skills/runaway-stopper/SKILL.md) | Find runaway Capy threads and subagents, stop or rotate them safely, and prevent repeats. Use for: find runaway threads, stop runaway jobs. (gstack) |
| [`setup-gbrain`](skills/setup-gbrain/SKILL.md) | Set up gbrain: install the CLI, initialize a PGLite or Supabase brain, register MCP and trust. Use for: setup gbrain, install gbrain, connect gbrain. (gstack) |
| [`swarm`](skills/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration. |
| [`sync-gbrain`](skills/sync-gbrain/SKILL.md) | Keep gbrain current with this repo and refresh agent search guidance in CLAUDE.md and AGENTS.md. Use for: sync gbrain, refresh gbrain, reindex repo. (gstack) |

### Product Planning, Specs & Workflows — Ingested (37)

| Skill | Description |
| :--- | :--- |
| [`ask-matt`](skills/ask-matt/SKILL.md) | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| [`automate-me`](skills/automate-me/SKILL.md) | Use for "automate me", "create/update/refresh my -mode skill", "turn/capture my preferences or working style into a skill", or wanting agents to follow how the user works. Drafts or revises a personal -mode skill via ... |
| [`autoplan`](skills/autoplan/SKILL.md) | Auto-review pipeline for feature plans/RFCs before coding: CEO, design, eng, DX (for PR code diffs, use /review). Use for: autoplan, review plan. (gstack) |
| [`bro`](skills/bro/SKILL.md) | Restate the last message in plain human language, with no jargon. |
| [`figure-it-out`](skills/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisi... |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| [`gstack`](skills/gstack/SKILL.md) | Picks the right gstack skill: planning, review, QA, shipping, docs, security or design. Use for: gstack, which gstack skill, route this with gstack. (gstack) |
| [`gstack-upgrade`](skills/gstack-upgrade/SKILL.md) | Upgrade gstack to the latest version. Use for: upgrade gstack, update gstack version. (gstack) |
| [`how`](skills/how/SKILL.md) | Use for "how does X work", code walkthroughs before changing something, and placement / ownership / layering questions ("where should this live", "which package owns this", "is this the right layer"). Explains subsyst... |
| [`in-your-own-words`](skills/in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use for /in-your-own-words. |
| [`ketchup`](skills/ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. List every item waiting on them with what they need to decide it from the reply alone. Use for /ketchup. |
| [`ketchup-video`](skills/ketchup-video/SKILL.md) | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. Use for /ketchup-video. |
| [`loop-me`](skills/loop-me/SKILL.md) | Grill me about specs for the workflows I want to build, within this workspace. |
| [`office-hours`](skills/office-hours/SKILL.md) | YC Office Hours: Startup mode (product/demand validation) and Builder mode (side-project/OSS ideation to design doc); not for narrow code/schema Q&A. (gstack) |
| [`plan-ceo-review`](skills/plan-ceo-review/SKILL.md) | CEO/founder-mode plan review. Use for: think bigger, expand scope, strategy review. (gstack) |
| [`plan-design-review`](skills/plan-design-review/SKILL.md) | Designer's eye plan review (interactive; for live-UI visual fixes, use /design-review). Use for: design plan review, review ux plan. (gstack) |
| [`plan-devex-review`](skills/plan-devex-review/SKILL.md) | Interactive developer experience plan review. Use for: developer experience review, dx plan review. (gstack) |
| [`plan-eng-review`](skills/plan-eng-review/SKILL.md) | Use when planning a feature or reviewing a plan: locks in architecture, data flow, edge cases, tests. Use for: plan a feature, review architecture. (gstack) |
| [`plan-tune`](skills/plan-tune/SKILL.md) | Self-tuning question sensitivity + developer psychographic for gstack (v1: observational). Use for: tune questions, stop asking me that. (gstack) |
| [`poteto-help`](skills/poteto-help/SKILL.md) | Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. Type /poteto-help with a question. |
| [`poteto-mode`](skills/poteto-mode/SKILL.md) | poteto's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. Use for poteto, /poteto-mode, or requests to work in this style. |
| [`recall`](skills/recall/SKILL.md) | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', ... |
| [`reflect`](skills/reflect/SKILL.md) | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill. Use when the user says reflect. |
| [`reframe`](skills/reframe/SKILL.md) | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. Use for /reframe. |
| [`setup-matt-pocock-skills`](skills/setup-matt-pocock-skills/SKILL.md) | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. |
| [`setup-pstack`](skills/setup-pstack/SKILL.md) | Configure which models pstack uses per role and at what reasoning budget. Detects your available models and writes an always-applied rule that overrides the skill defaults. Use for /setup-pstack, "configure pstack mod... |
| [`sharpen`](skills/sharpen/SKILL.md) | Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen. |
| [`software-factory`](skills/software-factory/SKILL.md) | Shared language for designing a software factory: the tasks it runs and the services it plugs into. |
| [`spec`](skills/spec/SKILL.md) | Turn vague intent into a precise, executable spec in five phases. Use for: spec this out, file an issue, write up a ticket. (gstack) |
| [`teach`](skills/teach/SKILL.md) | Teach the user a new skill or concept, within this workspace. |
| [`to-questionnaire`](skills/to-questionnaire/SKILL.md) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`to-spec`](skills/to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. |
| [`to-tickets`](skills/to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native bloc... |
| [`triage`](skills/triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| [`wait-what`](skills/wait-what/SKILL.md) | Stop. That last message did not land: re-pitch it. |
| [`wayfinder`](skills/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. |
| [`why`](skills/why/SKILL.md) | Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. Returns a cited read on decisions and tradeoffs. Use how for runtime behavior. |

### Browser & QA Automation — Ingested (6)

| Skill | Description |
| :--- | :--- |
| [`browse`](skills/browse/SKILL.md) | Drive a real browser via Aside: open pages, click flows, take screenshots, check console. Use for: browse a page, open this url, take page screenshot. (gstack) |
| [`open-gstack-browser`](skills/open-gstack-browser/SKILL.md) | Launch GStack Browser: AI-controlled Chromium with the sidebar extension baked in. Use for: open gstack browser, launch chromium. (gstack) |
| [`pair-agent`](skills/pair-agent/SKILL.md) | Pair a remote AI agent with your browser. Use for: pair with agent, connect remote agent. (gstack) |
| [`scrape`](skills/scrape/SKILL.md) | Pull data from a web page through the Aside browser (your real, already signed-in sessions). Use for: scrape this page, get data from, pull from. (gstack) |
| [`setup-browser-cookies`](skills/setup-browser-cookies/SKILL.md) | Import cookies from your real Chromium browser into the headless browse session. Use for: import browser cookies, login to test site. (gstack) |
| [`skillify`](skills/skillify/SKILL.md) | Codify the most recent successful /scrape flow into a permanent browser-skill on disk. Use for: skillify, codify this scrape, save this scrape. (gstack) |

### Writing, Docs & Skill Authoring — Ingested (14)

| Skill | Description |
| :--- | :--- |
| [`diagram`](skills/diagram/SKILL.md) | Turn English or mermaid into a diagram triplet: source, editable .excalidraw file, and rendered SVG + PNG. Use for: make a diagram, draw a diagram. (gstack) |
| [`document-generate`](skills/document-generate/SKILL.md) | Generate missing documentation from scratch for a feature, module, or entire project. Use for: write docs for this, generate documentation. (gstack) |
| [`document-release`](skills/document-release/SKILL.md) | Release documentation audit. Use for: update docs after ship, document what changed. (gstack) |
| [`make-pdf`](skills/make-pdf/SKILL.md) | Read first before any PDF (skip ReportLab, WeasyPrint or fpdf): one command turns markdown into a PDF. Use for: create pdf, write pdf, export pdf. (gstack) |
| [`no-prose`](skills/no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. Use for /no-prose. |
| [`perfect-docs`](skills/perfect-docs/SKILL.md) | The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code example checked against the source, every export c... |
| [`scaffold-exercises`](skills/scaffold-exercises/SKILL.md) | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stubs, or set up a new course section. |
| [`show-me-your-work`](skills/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). Local by default; commit it when a reviewer needs the trail to trust the result.... |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. Use for /technical-writing or when writing or reviewing docs, RFCs, readmes, PR d... |
| [`unslop`](skills/unslop/SKILL.md) | Cut AI tells from any writing. |
| [`write-skill`](skills/write-skill/SKILL.md) | Write or slim an agent skill without bloat: edit ladder, levels, drift and size checks, full diets. Use for: write a skill, improve this skill. (gstack) |
| [`writing-beats`](skills/writing-beats/SKILL.md) | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| [`writing-fragments`](skills/writing-fragments/SKILL.md) | Writing, explore: mine raw fragments, no structure yet. |
| [`writing-shape`](skills/writing-shape/SKILL.md) | Writing, exploit: shape raw material into an article, paragraph by paragraph. |

### Engineering Principles (pstack) — Ingested (24)

| Skill | Description |
| :--- | :--- |
| [`principle-attack-the-premise`](skills/principle-attack-the-premise/SKILL.md) | Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it. |
| [`principle-boundary-discipline`](skills/principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions. |
| [`principle-build-the-lever`](skills/principle-build-the-lever/SKILL.md) | Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by han... |
| [`principle-encode-lessons-in-structure`](skills/principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text. |
| [`principle-exhaust-the-design-space`](skills/principle-exhaust-the-design-space/SKILL.md) | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing. |
| [`principle-experience-first`](skills/principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones. |
| [`principle-explain-the-number`](skills/principle-explain-the-number/SKILL.md) | Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured somethin... |
| [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md) | Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate. |
| [`principle-foundational-thinking`](skills/principle-foundational-thinking/SKILL.md) | Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious. |
| [`principle-guard-the-context-window`](skills/principle-guard-the-context-window/SKILL.md) | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads. |
| [`principle-laziness-protocol`](skills/principle-laziness-protocol/SKILL.md) | Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem. |
| [`principle-make-operations-idempotent`](skills/principle-make-operations-idempotent/SKILL.md) | Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs. |
| [`principle-migrate-callers-then-delete-legacy-apis`](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers. |
| [`principle-minimize-reader-load`](skills/principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope. |
| [`principle-model-the-domain`](skills/principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files. |
| [`principle-never-block-on-the-human`](skills/principle-never-block-on-the-human/SKILL.md) | Apply when tempted to ask 'should I do X?' on reversible work. |
| [`principle-outcome-oriented-execution`](skills/principle-outcome-oriented-execution/SKILL.md) | Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code. |
| [`principle-prove-it-works`](skills/principle-prove-it-works/SKILL.md) | Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.' |
| [`principle-redesign-from-first-principles`](skills/principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. |
| [`principle-separate-before-serializing-shared-state`](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant. |
| [`principle-sequence-verifiable-units`](skills/principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order deliver... |
| [`principle-subtract-before-you-add`](skills/principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base. |
| [`principle-test-behavior-not-implementation`](skills/principle-test-behavior-not-implementation/SKILL.md) | Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change. |
| [`principle-type-system-discipline`](skills/principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust ... |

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
20. **`comment-sicko.md`**: Adversarial comment & workaround auditor paired with `no-comments`.
21. **`poteto-agent.md`**: Rigorous delegate subagent persona for `poteto-mode` playbooks.

---

## Installation & Usage

Install once for all projects, with one shared source for Codex and Antigravity:

```powershell
python scripts/install_skills.py --dry-run
python scripts/install_skills.py
```

On macOS or Linux, use `./install.sh` (requires Python 3). The default target is
`shared`; `--target codex` and `--target antigravity` use the same shared installation.

Repository skills are linked into `~/.agents/skills/<name>`. Codex reads that
location directly. `~/.gemini/config/skills` points to the same collection for
Antigravity App, CLI, and IDE compatibility. Windows uses directory junctions;
macOS and Linux use symbolic links. Keep this checkout at its installed location.
Edits and updates to existing repository skills are immediately available through
these links. Run the installer after pulling to register newly added skills.

To also share the collection with Claude Code and Cursor:

```powershell
python scripts/install_skills.py --target all
```

`--target claude` or `--target cursor` adds just that tool's compatibility link.
These links expose the same files; they do not create independent agent copies.
Skills that require tools or plugins still need those capabilities in the agent
where you invoke them. Application-managed built-in skills and plugins stay
separate.

The installer imports local-only skills from the selected agents, archives legacy
Codex and Antigravity copies, and preserves Codex's `.system` directory. It compares
all skill files, ignoring Git newline conversion and runtime caches. If installed
versions differ, it stops before changing files. To choose repository versions:

```powershell
python scripts/install_skills.py --target all --prefer-repository --dry-run
python scripts/install_skills.py --target all --prefer-repository
```

Previous folders, conflict details, and a move journal are retained under
`~/.agents/skill-backups/<timestamp>/`. Local-only conflicts require manual
reconciliation; `--prefer-repository` does not discard them. Backups are outside
skill discovery folders. Rerunning an unchanged installation makes no changes.

Reload skills or restart the agent after migration. Codex and Antigravity support
shared global discovery; see the [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)
and [Antigravity skill documentation](https://antigravity.google/docs/skills/).

For an explicitly project-specific installation, link this repository's `skills/`
folder to `<project>/.agents/skills`, or run
`python scripts/install_skills.py --scope project --project-dir /path/to/project`.
Global installation is recommended when skills should be available in every project.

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
