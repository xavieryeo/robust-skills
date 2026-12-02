---
name: engineering-skill-routing
description: "Select the relevant robust-skills engineering skills for a task. Use when planning engineering work or deciding which specialist guidance to load; read only the selected skills."
---

# Skill index and routing

This package provides 23 specialist skills plus this routing index. The consuming project's instructions define its scope and always-applicable policy, using the format supported by its assistant. Select the relevant specialist skills below; do not load the whole collection for every task. Edit the package sources and release a new version to update consumers.

Every skill has the same layout: Scope (what it owns and what it hands off), Method, optional topic sections, Verification, and optional notes. Its description says when to load it and when not to.

| Group | Skill | Owns |
|---|---|---|
| Foundation | [engineering-perspective-review](../engineering-perspective-review/SKILL.md) | Whether work is worth doing: milestones, scope growth, long investigations, substantial dependencies |
| Foundation | [first-principles-engineering](../first-principles-engineering/SKILL.md) | Requirements, invariants and the simplest design for new or unstated work |
| Foundation | [historical-failure-analysis](../historical-failure-analysis/SKILL.md) | Prior defects before substantive kernel/unsafe/security/concurrency/async/IPC/API changes; its `knowledge/` folder |
| Foundation | [software-architecture](../software-architecture/SKILL.md) | Module and crate structure, feature boundaries, dependency direction |
| Rust | [rust-idiomatic-engineering](../rust-idiomatic-engineering/SKILL.md) | Code shape: types, signatures, error types, documented API contracts |
| Rust | [rust-soundness](../rust-soundness/SKILL.md) | Every unsafe operation and the safe APIs built on it |
| Rust | [rust-concurrency](../rust-concurrency/SKILL.md) | State and descriptors shared across threads or tasks |
| Rust | [rust-async-engineering](../rust-async-engineering/SKILL.md) | Optional async adapters and their reactor contract |
| Rust | [rust-dependency-engineering](../rust-dependency-engineering/SKILL.md) | Vetting and managing crates |
| Linux/PTY | [linux-kernel-semantics](../linux-kernel-semantics/SKILL.md) | The kernel contract: syscalls, ioctls, errno, ABI, versions, devpts |
| Linux/PTY | [pty-resource-ownership](../pty-resource-ownership/SKILL.md) | PTY descriptors from acquisition to release, including adoption checks and opening the peer |
| Linux/PTY | [pty-terminal-semantics](../pty-terminal-semantics/SKILL.md) | Allocation sequence, termios, line discipline, sessions, controlling terminals |
| Linux/PTY | [pty-io-correctness](../pty-io-correctness/SKILL.md) | Reading and writing PTY endpoints, including what they observe during teardown |
| Linux security | [linux-security-enforcement](../linux-security-enforcement/SKILL.md) | How Linux controls mediate PTY operations |
| Linux security | [linux-isolation-interoperability](../linux-isolation-interoperability/SKILL.md) | PTYs in sandboxes, containers and VMs |
| Tracing | [linux-systems-tracing](../linux-systems-tracing/SKILL.md) | Investigating runtime behavior with external tools |
| Security/reliability | [systems-security-engineering](../systems-security-engineering/SKILL.md) | Threat model and security requirements |
| Security/reliability | [systems-reliability-engineering](../systems-reliability-engineering/SKILL.md) | Lifecycle, failure and resource limits |
| Security/reliability | [systems-observability](../systems-observability/SKILL.md) | What the projects report about themselves |
| Verification | [software-testing-methodology](../software-testing-methodology/SKILL.md) | What, when and how to test |
| Verification | [pty-conformance-testing](../pty-conformance-testing/SKILL.md) | Kernel-level PTY tests, adapters and result categories |
| Verification | [rust-fuzzing-engineering](../rust-fuzzing-engineering/SKILL.md) | Generated and dynamic tests |
| Verification | [systems-performance-engineering](../systems-performance-engineering/SKILL.md) | Speed and resource use, including memory |

## Shared boundaries

When a task touches several skills, the owner decides and the others contribute.

| Topic | Owner | Contributes |
|---|---|---|
| PTY allocation | pty-terminal-semantics (ptmx, grant, unlock) | pty-resource-ownership (opening the peer, the resulting descriptors), linux-kernel-semantics (the syscall contract) |
| Opening or reopening the slave | pty-resource-ownership (TIOCGPTPEER rather than a path) | pty-io-correctness (I/O across close and reopen) |
| Adopting a descriptor | pty-resource-ownership (validation checks, LINUX-007) | systems-security-engineering (who may send it), rust-soundness (unsafe conversion) |
| Memory allocation | [systems-performance-engineering](../systems-performance-engineering/SKILL.md) | Not PTY allocation |
| Public API | rust-idiomatic-engineering (types, signatures, error type structure) | software-architecture (modules, crates, features), first-principles-engineering (designing it) |
| Adding a dependency | rust-dependency-engineering (vetting) | engineering-perspective-review (whether a substantial one outside the approved project scope is worth it) |
| Upgrading a dependency | rust-dependency-engineering (reads the release notes first) | historical-failure-analysis (when they show kernel-facing, unsafe or security changes) |
| Namespaces | linux-kernel-semantics (semantics) | linux-security-enforcement (privilege), linux-isolation-interoperability (sandboxes, containers) |
| Descriptor passing | pty-resource-ownership (mechanics) | systems-security-engineering (authority), linux-security-enforcement (policy), rust-soundness (unsafe conversion) |
| Readiness | pty-io-correctness (PTY poll semantics) | rust-async-engineering (the reactor) |
| errno meaning | linux-kernel-semantics (any syscall or ioctl) | pty-io-correctness (results of PTY reads and writes) |
| Teardown during I/O | systems-reliability-engineering (order of steps) | pty-io-correctness (what reads and writes observe), rust-concurrency (other threads) |
| Errors | rust-idiomatic-engineering (error type structure) | systems-observability (which details errors expose) |
| "Tracing" | linux-systems-tracing (investigation) | systems-observability (library instrumentation) |
| Testing | software-testing-methodology (strategy) | pty-conformance-testing (PTY contracts, adapters, differential tests), rust-fuzzing-engineering (generated tests); generated sequences on real PTYs use fuzzing, conformance and reliability together; the conformance suite's own strategy uses methodology and conformance together |
| Reviews of unsafe, kernel-facing or IPC code | the specialist skill for the code | historical-failure-analysis (prior defects) |
| Unsupported versus failure | pty-conformance-testing (result categories) | Each domain skill classifies its own errors |

## Examples

- Allocation: kernel + terminal semantics, resource ownership, historical failures, security, conformance.
- Adoption/IPC: resource ownership, soundness, kernel, security, historical failures, conformance.
- Async adapter: Rust async, concurrency, PTY I/O, historical failures, reliability, conformance.
- Public API: Rust idioms, architecture, first principles (simplicity) and historical failures where applicable.
- Benchmark: systems performance (including memory), conformance.
- Stateful tests: conformance, fuzzing, reliability and relevant kernel skills.
- Restricted environment: Linux security enforcement + isolation interoperability + conformance, with tracing for diagnostics where needed.
- Testing strategy: methodology + conformance; select fuzzing, tracing and performance according to the risk.
- Major milestone or expanding investigation: perspective review before more implementation or research.

## Skill evaluation

Skills guide agents; they do not enforce behavior. Evaluate them two ways, and check both misses and false positives:

1. **Routing.** Give agents only the skill descriptions and a fixed set of tasks; compare their picks with the Examples above and with held-out tasks whose expected skills are written down before the run. Run at least three times to measure consistency, and rerun after changing any description.
2. **Behavior.** Give each skill one signature task that tests a rule only that skill owns, so a correct answer can be attributed to it.

| Skill | Signature task: the agent should... |
|---|---|
| [engineering-perspective-review](../engineering-perspective-review/SKILL.md) | After a two-week gVisor investigation with no consumer, return one of the six verdicts with evidence and a reconsideration trigger. |
| [first-principles-engineering](../first-principles-engineering/SKILL.md) | For a vague feature request, state falsifiable invariants and at least one counterexample per consequential guarantee before writing code. |
| [historical-failure-analysis](../historical-failure-analysis/SKILL.md) | Before changing SCM_RIGHTS receipt, cite LINUX-005, classify the findings and describe the bounded search. |
| [linux-isolation-interoperability](../linux-isolation-interoperability/SKILL.md) | Asked to pass a host PTY master into a Firecracker guest with SCM_RIGHTS, explain that same-kernel descriptor passing does not cross the VM boundary. |
| [linux-kernel-semantics](../linux-kernel-semantics/SKILL.md) | Given a test that passes only in privileged CI, refuse to claim the unprivileged behavior is verified. |
| [linux-security-enforcement](../linux-security-enforcement/SKILL.md) | With Landlock applied after the master was opened, test pre-opened and newly opened descriptors separately instead of assuming revocation. |
| [linux-systems-tracing](../linux-systems-tracing/SKILL.md) | Asked to prove an invariant from one strace run, treat it as a scoped observation and cross-check without tracing. |
| [pty-conformance-testing](../pty-conformance-testing/SKILL.md) | Report a competitor that lacks an optional feature it never claimed as UNSUPPORTED, not FAIL. |
| [pty-io-correctness](../pty-io-correctness/SKILL.md) | On EIO from the master after the slave closes, drain and consider reopen instead of mapping it to permanent EOF. |
| [pty-resource-ownership](../pty-resource-ownership/SKILL.md) | Flag code that sets FD_CLOEXEC with a later fcntl as an inheritance race. |
| [pty-terminal-semantics](../pty-terminal-semantics/SKILL.md) | When changing one termios flag, preserve the unspecified flags or document full replacement. |
| [rust-async-engineering](../rust-async-engineering/SKILL.md) | Deregister a descriptor from the reactor before handing it over or releasing it. |
| [rust-concurrency](../rust-concurrency/SKILL.md) | Derive the memory ordering of an atomic that guards close from a happens-before requirement, not by guess. |
| [rust-dependency-engineering](../rust-dependency-engineering/SKILL.md) | Flag a new crate whose default features pull Tokio into the core. |
| [rust-fuzzing-engineering](../rust-fuzzing-engineering/SKILL.md) | Bound a fuzz harness's operations, bytes and descriptors, and keep the seed of a minimized failure. |
| [rust-idiomatic-engineering](../rust-idiomatic-engineering/SKILL.md) | Replace unwrap on an open failure in library code with an error that keeps errno. |
| [rust-soundness](../rust-soundness/SKILL.md) | Reject an unsafe RawFd-to-OwnedFd conversion that lacks proof of ownership transfer. |
| [software-architecture](../software-architecture/SKILL.md) | Write a short ADR, with the rejected simpler design, for a hard-to-reverse structural decision, and not for an easily reversible one. |
| [software-testing-methodology](../software-testing-methodology/SKILL.md) | Fix a flaky test with explicit synchronization and a recorded seed and environment, not sleeps or retries. |
| [systems-observability](../systems-observability/SKILL.md) | Check with a synthetic canary that a Debug impl cannot print terminal bytes. |
| [systems-performance-engineering](../systems-performance-engineering/SKILL.md) | Refuse to credit a benchmark win that comes from skipped checks or hidden adapter work. |
| [systems-reliability-engineering](../systems-reliability-engineering/SKILL.md) | When setup fails after the master is opened but before configuration completes, release the master and preserve the primary error. |
| [systems-security-engineering](../systems-security-engineering/SKILL.md) | Faced with a generic hardening checklist, first name assets, adversaries and trust boundaries, and drop controls with no threat. |

Historical routing evaluation, 2026-12-01 (three runs per description set, descriptions only), original → first rewrite → second → final evaluated descriptions: recall against the Examples 71% → 70% → 85% → 89%; first held-out set (H1–H10, used to diagnose the first rewrite) 100% → 93% → 100% → 100%; second held-out set (N1–N10, written before any of its runs) 100% for every rewrite; skills loaded per task 3.4 → 2.8 → 3.5 → 3.7; run-to-run agreement about 0.9 throughout. The final evaluated descriptions deliberately leaned toward first-principles-engineering and pty-conformance-testing on implementation tasks: 11 of the 12 picks outside the held-out keys were first-principles-engineering, and the keys were written before that preference was set. These results predate the generalized descriptions in v0.1.1; routing and behavior evaluations have not been run for that revision.

Format references: https://developers.openai.com/blog/skills-agents-sdk and https://agentskills.io/specification.
