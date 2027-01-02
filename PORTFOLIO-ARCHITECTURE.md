# Portfolio Architecture

Status: **Canonical**  
Owner: **gcomneno**  
Baseline inventory: **2026-09-13**

## Purpose

This document defines the portfolio architecture for repositories owned by `gcomneno`.

The account contains software products, infrastructure, learning laboratories, research experiments, upstream contribution working copies, creative work, archives and sandboxes. These repositories are intentionally not treated as peers.

The architecture separates:

```text
profile -> portfolio category -> repository -> lifecycle status
```

The profile repository is the presentation layer. This document is the governance layer.

## Principles

1. Repository count is not itself a quality signal.
2. Every repository has one primary portfolio category.
3. Lifecycle status and portfolio category are separate dimensions.
4. A learning repository must not be presented as production experience.
5. An upstream fork or contribution working copy must not be presented as an original product.
6. Creative work is legitimate portfolio material, but remains separate from the engineering portfolio.
7. Sandboxes and archives may exist without appearing in the public profile.
8. `gcomneno/gcomneno` is the canonical entry point for the public portfolio; it is not a dumping ground for operational state.
9. Changes to visibility, archival state, naming or portfolio promotion should follow an explicit review rather than repository deletion by default.

## Portfolio categories

### 1. Portfolio & Governance
Identity, governance and cross-repository architecture.

### 2. Infrastructure & Tooling
Reusable development infrastructure and operational tooling.

### 3. Products & Utilities
Original software with a concrete user or operational purpose.

### 4. Learning & Education
Courses, study repositories and verification-oriented learning laboratories.

### 5. Research & Experiments
Reproducible technical, mathematical or computational investigations and prototypes.

### 6. OSS Contributions
Forks or working copies whose primary purpose is contribution to an upstream project.

### 7. Creative & Narrative
Narrative, social and other creative work.

### 8. Archive & Sandbox
Historical snapshots, retired repositories and intentionally disposable experimental environments.

## Lifecycle statuses

| Status | Meaning |
| --- | --- |
| `CORE` | Foundational to identity, governance or the principal engineering portfolio. |
| `ACTIVE` | Intentionally maintained or relevant to the current portfolio. This does not imply continuous development. |
| `LAB` | Learning or training repository whose educational status must remain explicit. |
| `ARCHIVE` | Historical or concluded work retained for evidence or reference. |
| `SANDBOX` | Experimental environment that may be reset, replaced or discarded. |
| `CREATIVE` | Creative/narrative work governed outside the engineering portfolio. |

## Portfolio decisions

| Decision | Meaning |
| --- | --- |
| `KEEP` | Keep the repository and its current portfolio role. |
| `PROMOTE` | Increase its visibility in the public profile or selected-project surfaces. |
| `ARCHIVE` | Preserve history but mark the repository as concluded/archived. |
| `REVIEW` | Identity, category, naming, visibility or continued value needs explicit examination. |

No repository is deleted merely because it is not promoted.

# Canonical inventory

This privacy-safe historical snapshot lists **45 repositories** recorded as public on 2026-09-13. Entries designated private in the original inventory are intentionally omitted.

The snapshot is not an exhaustive account inventory and does not establish current repository visibility. The former account-wide total cannot be reconstructed from the public entries alone.

## 1. Portfolio & Governance

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `gcomneno` | CORE | public | PROMOTE |
| `.github` | CORE | public | KEEP |

## 2. Infrastructure & Tooling

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `ubuntu-system-tools` | ACTIVE | public | PROMOTE |

## 3. Products & Utilities

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `smart-file-organizer` | CORE | public | PROMOTE |
| `giadaware-ai` | CORE | public | PROMOTE |
| `giadaware-ui-components` | ACTIVE | public | KEEP |
| `grocery-deal-intelligence` | ACTIVE | public | KEEP |
| `semantic-mail-archivist` | ACTIVE | public | KEEP |
| `lele-manager` | ACTIVE | public | KEEP |
| `atelier-kit` | ACTIVE | public | PROMOTE |

## 4. Learning & Education

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `cyse-lab` | LAB | public | KEEP |
| `build-a-database-lab` | LAB | public | KEEP |
| `build-your-own-redis-lab` | LAB | public | KEEP |
| `linux-container-lab` | LAB | public | KEEP |
| `yocto-qemu-mini-lab` | LAB | public | KEEP |
| `oop-in-c-lab` | LAB | public | KEEP |
| `boardlab` | LAB | public | KEEP |
| `js-lab-didattico` | LAB | public | KEEP |
| `system-design-study` | LAB | public | KEEP |
| `distributed-systems-study` | LAB | public | KEEP |
| `software-architecture-study` | LAB | public | KEEP |
| `physics-study` | LAB | public | KEEP |
| `kleis-corso-sviluppo-software` | LAB | public | KEEP |
| `concorso-inps-assistente-informatico` | LAB | public | KEEP |
| `web` | LAB | public | KEEP |

## 5. Research & Experiments

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `digit-probe` | ACTIVE | public | PROMOTE |
| `lotto-digit-coverage-dynamics` | ACTIVE | public | KEEP |
| `system-log-dynamics` | ACTIVE | public | KEEP |
| `petra` | ACTIVE | public | PROMOTE |
| `gyte` | ACTIVE | public | KEEP |
| `gyte-ai-learning-pipeline` | ACTIVE | public | KEEP |
| `midas` | ACTIVE | public | KEEP |
| `turbo-bucketizer` | ACTIVE | public | KEEP |
| `lasagna-v2` | ACTIVE | public | KEEP |
| `oeis-probe` | ACTIVE | public | KEEP |
| `integer-structural-search` | ACTIVE | public | KEEP |

## 6. OSS Contributions

These repositories are contribution working copies/forks. Their portfolio value is the accepted upstream work, not ownership of the upstream project.

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |
| `rockcraft` | ACTIVE | public | KEEP |
| `craft-parts` | ACTIVE | public | KEEP |
| `snapcraft` | ACTIVE | public | KEEP |
| `craft-cli` | ACTIVE | public | KEEP |
| `vscode-bitbake` | ACTIVE | public | PROMOTE |
| `tree-sitter-bitbake` | ACTIVE | public | KEEP |
| `bmaptool` | ACTIVE | public | KEEP |
| `craft-application` | ARCHIVE | public | KEEP |
| `craft-providers` | ARCHIVE | public | KEEP |

## 7. Creative & Narrative

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |

## 8. Archive & Sandbox

| Repository | Status | Visibility | Decision |
| --- | --- | --- | --- |

`craft-application` and `craft-providers` are lifecycle `ARCHIVE` but remain categorized under **OSS Contributions**, because category and lifecycle are independent dimensions.


# Baseline status distribution

The following counts cover only the 45 entries in the public historical snapshot, not the full account.

| Status | Count |
| --- | ---: |
| CORE | 4 |
| ACTIVE | 24 |
| LAB | 15 |
| ARCHIVE | 2 |
| SANDBOX | 0 |
| CREATIVE | 0 |
| **Total** | **45** |

# Post-baseline portfolio changes

## 2026-09-18 — discontinued public projects

The maintainer explicitly discontinued `grocery-deal-intelligence` and
`semantic-mail-archivist`. Their public GitHub repository endpoints no longer
resolve.

They remain listed in the dated **2026-09-13 canonical inventory** above only
because that inventory is a historical snapshot of the verified account state
on that date. They are no longer active public-profile candidates and are no
longer eligible sources for generated Latest Updates.

This lifecycle delta intentionally does not rewrite the dated baseline inventory
or its status distribution.

## 2026-09-29 — Mautic contribution working copy

`gcomneno/mautic` was created as a public fork of `mautic/mautic` for upstream
contribution work.

| Repository | Category | Status | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `mautic` | OSS Contributions | ACTIVE | public | KEEP |

The working copy is not itself evidence of accepted upstream contribution.
Mautic work becomes eligible for the selected merged-upstream profile list only
after the corresponding pull request is verified as merged upstream.

## 2026-09-30 — TheAlgorithms/Python contribution working copy

`gcomneno/TheAlgorithms-Python` was created as a public fork of
`TheAlgorithms/Python`. Pull request
[#15466](https://github.com/TheAlgorithms/Python/pull/15466) was subsequently
merged upstream.

| Repository | Category | Status | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `TheAlgorithms-Python` | OSS Contributions | ACTIVE | public | PROMOTE |

The profile may represent the verified accepted upstream work without presenting
the fork as an original product.

## 2026-10-02 — promoted verification-oriented learning artifact

`GiadaWare Operations Execution Engine Lab` was promoted to the public profile
as a verification-oriented learning laboratory after publication of its
versioned source artifact on Zenodo.

| Public artifact | Classification | Decision | Public evidence |
| --- | --- | --- | --- |
| GiadaWare Operations Execution Engine Lab | Learning & Education / LAB | PROMOTE | [Zenodo v1.0.0](https://doi.org/10.5281/zenodo.23098075) |

The public representation is intentionally anchored to the DOI-backed archival
record. This post-baseline change does not rewrite the dated 2026-09-13
repository inventory or its status distribution.

## 2026-10-03 — Lasagna 2 validated V2 release and archival publication

`lasagna-v2` completed its current V2 physical-layout validation cycle and
published version `v0.2.2` as an archival software artifact on Zenodo.

On the project's frozen synthetic validation corpus of 1,575 cases, V2 reduces
the encoded corpus size from 1,875,150 bytes to 1,500,750 bytes relative to V1,
a reduction of approximately 19.97%. The measured saving is entirely accounted
for by reducing per-segment metadata from 64 bytes to 32 bytes; the residual
payload remains unchanged at 806,400 bytes.

This is specifically a V2-vs-V1 result on the project's controlled frozen
corpus. It is not a claim of general superiority over general-purpose or
domain-specific compression codecs.

| Repository | Category | Status | Decision | Public evidence |
| --- | --- | --- | --- | --- |
| `lasagna-v2` | Research & Experiments | ACTIVE | PROMOTE | [GitHub v0.2.2](https://github.com/gcomneno/lasagna-v2/releases/tag/v0.2.2) · [Zenodo v0.2.2](https://doi.org/10.5281/zenodo.23119692) |

This post-baseline promotion supersedes the earlier `KEEP` decision for current
profile presentation without rewriting the dated baseline inventory or the
historical review-pass record.

## 2026-10-05 — PETRA repository renamed to Agnostic SHAPES Core

The public research repository formerly named `petra` was renamed to
`agnostic-shapes-core` after the architectural separation of the
interpretation-agnostic SHAPES carrier from PETRA-specific semantics.

The repository now represents:

```text
Agnostic SHAPES Core (ASHES)
├── SHAPES
│   └── interpretation-agnostic structural core
├── PETRA
│   └── pluggable prime/exponent interpretation layer
└── future interpretation layers
```

PETRA remains an active maintained interpretation layer inside the repository;
it is no longer the identity of the repository itself.

| Repository | Category | Status | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `agnostic-shapes-core` | Research & Experiments | ACTIVE | public | PROMOTE |

This rename supersedes `petra` as the current public repository identity and
Latest Updates source. The dated 2026-09-13 baseline inventory, earlier review
passes, release history and historical PET/PETRA references remain unchanged.

## 2026-10-18 — independent ASHES and interpretation distributions

The public `agnostic-shapes-core` repository remains classified as
Research & Experiments / ACTIVE / public / PROMOTE.

The v4.0.0 release establishes ASHES as an independent distribution
containing only the maintained `shapes` and `tensor_view` runtime packages.

PETRA `petra-v0.1.0` is a separate `petra-interpretation` distribution
depending on ASHES >=4,<5, with LRPE as the initial maintained executable
interpretation policy.

COLLATZ `collatz-v0.1.0` is a separate `collatz-interpretation`
distribution depending on ASHES >=4,<5, without a PETRA dependency.
Its structural-seed interpretation is not the Collatz 3n+1 iteration
and carries no conjecture-proof claim.

All three have public GitHub Releases. PyPI publication and new Zenodo
version DOIs are not claimed by these releases.

This entry supersedes the former bundled-runtime description without
rewriting historical PETRA provenance or creating additional portfolio rows.

## 2026-10-23 — SDR Spectrum Lab public learning promotion

`gcomneno/sdr-spectrum-lab` is a documented learning laboratory for
reproducible DSP and SDR study, with synthetic signals, offline I/Q analysis,
spectral detection and signal-classification experiments.

| Repository | Category | Status | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `sdr-spectrum-lab` | Learning & Education | LAB | public | PROMOTE |

The publication preflight passed all 71 software regression tests.
Physical RX-only reception remains a separate qualification step.
The laboratory is presented under Learning in Public in both profile languages.
This addition does not rewrite the dated baseline inventory or its counts.

## 2026-11-04 — Current classification and governance alignment

The following current classifications supersede their corresponding
2026-09-13 historical classifications. The dated inventory and its
public-snapshot counts remain unchanged.

| Repository | Current category | Lifecycle | Decision |
| --- | --- | --- | --- |
| `gyte` | Products & Utilities | ACTIVE | KEEP |
| `gyte-ai-learning-pipeline` | Products & Utilities | ACTIVE | KEEP |
| `system-log-dynamics` | Learning & Education | LAB | KEEP |

The following public repositories were identified after the historical
baseline and are recorded without automatic profile promotion.

| Repository | Category | Lifecycle | Decision |
| --- | --- | --- | --- |
| `laravel-postgres-docker-baseline` | Learning & Education | LAB | KEEP |
| `python-service-foundation` | Learning & Education (provisional) | LAB (provisional) | REVIEW |
| `comunica` | OSS Contributions | ACTIVE | KEEP |
| `godzilla-gdz1` | Research & Experiments | ACTIVE | KEEP |

The Python Service Foundation classification remains provisional because
its public documentation combines production-baseline positioning with
early learning-lab maturity. The contribution role of the public Comunica
fork also remains subject to maintainer confirmation. Neither repository
is promoted to the public profile by this governance record.

## 2026-12-11 — CashFlow Studio public product promotion

CashFlow Studio is an experimental local-first personal cash flow
simulator distributed as a standalone offline HTML application.

Its first public MIT-licensed release is KISS Edition v0.3.0.
The application has 23 passing automated engine tests and a
reproducible standalone build.

| Repository | Category | Lifecycle | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `cashflow-studio` | Products & Utilities | ACTIVE | public | PROMOTE |

Public evidence: [GitHub v0.3.0](https://github.com/gcomneno/cashflow-studio/releases/tag/v0.3.0).

This promotion adds a current portfolio entry without rewriting
the historical baseline inventory or its counts.

## 2026-12-13 — Retirement of CYSE-Lab and Lasagna 2

- `cyse-lab` was deleted and is not part of the current portfolio.
- `lasagna-v2` remains a read-only public archive, not a maintained
  project or a source for Latest Updates.

This supersedes the earlier portfolio decisions for these repositories.
The dated inventory, review records, and published research artifacts
remain historical evidence, not statements of current support.

## 2026-12-25 — JANUS8664 portfolio promotion

JANUS8664 is a technically qualified lossless compression engine
derived from research into reversible contextual representations.

| Repository | Category | Lifecycle | Visibility | Decision |
| --- | --- | --- | --- | --- |
| `janus` | Products & Utilities | ACTIVE | public | PROMOTE |

The v0.1.0 private release candidate is technically qualified.
Public binary distribution remains pending. No public GitHub Release
is claimed.

The repository is presented in Selected Projects and Selected Research,
with one primary portfolio category.

Public evidence: [JANUS8664](https://github.com/gcomneno/janus) and
[HABEMUS JANUS](https://giadaware-portal.giancarlo-cicellyn.workers.dev/riflessioni/habemus-janus/).

This promotion preserves the historical baseline inventory and counts.

## 2026-12-25 — JANUS8664 public release

The preceding JANUS8664 promotion decision remains historical evidence.

Public binary distribution began on December 25, 2026.
The official [v0.1.0 release](https://github.com/gcomneno/janus/releases/tag/v0.1.0) provides
the qualified Linux x86_64 executable as proprietary freeware.

Anonymous download and package integrity have been verified.
Technical qualification is not independent legal certification.

Portfolio category, lifecycle and visibility remain unchanged.

## 2026-12-29 — BoardLands repository identity

The public repository previously named `boardlab` is now
[`boardlands`](https://github.com/gcomneno/boardlands).

Its Learning & Education / LAB / KEEP classification is unchanged.
The current bilingual profile and positive Latest Updates allowlist use
the canonical repository identity. The dated historical inventory and
its counts remain unchanged.

# Presentation policy

The profile README should remain selective. It should emphasize, in order:

1. selected original engineering projects;
2. accepted upstream open-source contributions;
3. selected research;
4. learning in public, explicitly identified as learning;
5. only then supporting or historical material when useful.

The profile SHOULD NOT enumerate every repository merely because it exists.

Projects explicitly discontinued after a dated portfolio baseline are removed
from manually curated profile sections and positive Latest Updates eligibility
without retroactively rewriting that historical baseline.

Private governance, personal operations, private health tooling, creative archives and sandboxes are not automatically candidates for public promotion.

## Presentation alignment gate — recorded 2026-09-18; repository identities subsequently updated

The English and Italian profile READMEs were checked against the canonical `PROMOTE` decisions.

- `gcomneno` is the profile surface itself.
- `atelier-kit`, `smart-file-organizer`, `giadaware-ai`, `digit-probe`, `agnostic-shapes-core` and `vscode-bitbake` are represented in the public profile through selected-project, operational-project, selected-research or open-source sections.
- `agnostic-shapes-core` is public and remains `Research & Experiments / ACTIVE / PROMOTE`; its public profile representation is therefore required by the current portfolio decision.
- Repositories marked `KEEP` may still appear when they strengthen the portfolio narrative; `PROMOTE` is not an exclusivity list.
- English and Italian profile surfaces follow the same presentation structure.

**Gate:** `PUBLIC_PROMOTE_COVERAGE=PASS`.

# Review queue

## Review pass 1 — 2026-09-12

The first `inspect -> classify -> decide` pass produced these decisions without renaming, archiving or changing repository visibility:

| Repository | Classification | Decision | Result |
| --- | --- | --- | --- |
| `web` | Learning & Education / LAB | KEEP | Umbrella web-learning lab with distinct Laravel and PHP sub-labs; generic name alone is not sufficient reason to mutate it. |
| `petra` | Research & Experiments / ACTIVE | PROMOTE | Maintained PETRA runtime with canonical specification, CLI and tests; the PET-to-PETRA replacement program is complete. |
| `lasagna-v2` | Research & Experiments / ACTIVE | KEEP | Explicit research MVP with CLI, `.lsg2` format, demos, tests and CI/security tooling. |

### Remaining review queue

No repositories remained in the review queue after the 2026-09-12 pass. Current unresolved governance decisions are recorded under Post-baseline portfolio changes.

Review means **inspect before mutation**. No rename, visibility change, archive action or deletion follows automatically from this document.

# Governance rule

Future repositories should be created only when they have an explicit answer to all four questions:

1. What primary portfolio category owns this repository?
2. What lifecycle status does it start with?
3. Why is a separate repository preferable to extending an existing one?
4. Should it appear in the public profile now, later, or never?

If those answers are absent, repository creation should default to `REVIEW` rather than silently expanding the portfolio.

## 2027-01-02 — GEW activity-feed admission

GiadaWare Engineering Workflow is explicitly eligible for the public Latest
Updates feed. This does not promote it to the manually curated project,
research or learning sections. The profile repository itself remains excluded.
Public visibility and the existing eligibility and privacy checks still apply.
