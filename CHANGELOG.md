# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.29.1+langfuse.4.107.0.20261230](https://github.com/genai-rs/langfuse-client-base/compare/v0.29.0+langfuse.4.107.0.20261230...v0.29.1+langfuse.4.107.0.20261230) - 2027-01-01

### Other

- Renovate finds new timvw-rust versions and leaves openapi-generator alone

## [0.29.0+langfuse.4.107.0.20261230](https://github.com/genai-rs/langfuse-client-base/compare/v0.28.0+langfuse.4.101.0.20261219...v0.29.0+langfuse.4.107.0.20261230) - 2026-12-31

### Added

- [**breaking**] update generated client

### Other

- *(deps)* Update rust minor updates
- *(deps)* Update rust patch updates
- *(deps)* Update Rust crate timvw-rust-runtime to ^0.4.2

## [0.28.0+langfuse.4.101.0.20261219](https://github.com/genai-rs/langfuse-client-base/compare/v0.27.0+langfuse.4.94.0.20261208...v0.28.0+langfuse.4.101.0.20261219) - 2026-12-19

### Added

- [**breaking**] update generated client

## [0.27.0+langfuse.4.94.0.20261208](https://github.com/genai-rs/langfuse-client-base/compare/v0.26.1...v0.27.0+langfuse.4.94.0.20261208) - 2026-12-08

### Added

- [**breaking**] update generated client
- derive the nightly commit type from the public-API diff
- add the spec date to the Langfuse build metadata
- add the Langfuse version to releases as build metadata

### Other

- show the stamped version in the release PR's title and body
- remove stray spec copy committed by accident
- ignore non-string $ref keys when resolving spec references
- update generated client

## [0.26.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.26.0...v0.26.1) - 2026-11-19

### Fixed

- decode a missing required nullable field as None

### Other

- stop running CI on label events

## [0.26.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.25.1...v0.26.0) - 2026-11-18

### Added

- [**breaking**] dates are jiff types instead of chrono

## [0.25.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.25.0...v0.25.1) - 2026-11-17

### Fixed

- *(census)* report tuple-variant payload and apis::Error changes

### Other

- *(deps)* Update Rust crate timvw-rust-runtime to ^0.4.1
- update generated client
- audit markdown against the current code

## [0.25.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.24.0...v0.25.0) - 2026-11-14

### Added

- [**breaking**] regenerate from the current Langfuse spec

## [0.24.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.23.0...v0.24.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.29.0 (runtime 0.4)

## [0.23.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.22.0...v0.23.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.27.0 (runtime 0.3); WebAssembly

## [0.22.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.21.0...v0.22.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.26.0 (runtime 0.2): SecretString credentials, per-call options

## [0.21.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.20.1...v0.21.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.25.0, send through timvw-rust-runtime (tower)

## [0.20.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.20.0...v0.20.1) - 2026-11-12

### Fixed

- restore timvw-rust generator default to 0.24.0

### Other

- stop gating generation on downstream consumers

## [0.20.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.19.0...v0.20.0) - 2026-11-10

### Added

- [**breaking**] generate with timvw-rust 0.22.0

### Other

- regenerate with timvw-rust 0.22.0

## [0.19.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.18.0...v0.19.0) - 2026-11-10

### Added

- [**breaking**] generate with timvw-rust 0.21.0
- schemaDefaultDocs, nullableUnionFields, typedEnumParameters, deprecatedAttributes

### Other

- regenerate with timvw-rust 0.21.0
- *(deps)* Update Rust crate tokio to 1.54.1
- timvw-rust no longer extends the stock rust generator
- timvw-rust 0.20.0
- timvw-rust 0.19.0 (fixed stock options are no longer configurable)
- link the generator's README instead of a design doc artifact
- generate with timvw-rust 0.18.0

## [0.18.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.17.0...v0.18.0) - 2026-11-07

### Added

- [**breaking**] role-based auth for blob storage integrations

### Other

- update generated client
- generate with timvw-rust 0.17.0

## [0.17.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.16.2...v0.17.0) - 2026-11-06

### Other

- update generated client
- accept any upload-artifact major version
- *(deps)* Update github-actions
- *(deps)* Update Rust crate wiremock to 0.6.5

## [0.16.2](https://github.com/genai-rs/langfuse-client-base/compare/v0.16.1...v0.16.2) - 2026-11-05

### Fixed

- drop the 3.1 const keyword while composing the generator input

### Other

- re-resolve the base crate before checking the downstream patch
- check downstream against the consumer's crates.io release line
- compare pipeline PRs' public API against their base commit
- *(deps)* Update Rust crate bon to 3.10.3
- generate with timvw-rust 0.2.0 and drop the post-processing scripts
- generate with the timvw-rust generator image
- add public-API reference check

## [0.16.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.16.0...v0.16.1) - 2026-10-27

### Other

- grant shared security workflow its permissions
- switch to shared genai-rs workflows
- add mocked-HTTP smoke tests
- tidy the README warning callout
- replace GitHub alert syntax rustdoc 1.88 rejects
- fail on rustdoc warnings, add docs.rs metadata and Renovate lockfile maintenance
- pin downstream wrapper check to langfuse-ergonomic 0.16 bump
- *(renovate)* move security-update settings into vulnerabilityAlerts

## [0.16.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.15.0...v0.16.0) - 2026-10-27

### Added

- record generation input provenance

### Fixed

- do not panic on non-object deepObject query values
- authenticate generated-client publication
- include executed helpers in generation provenance
- preserve published v3 APIs during client generation

### Other

- exclude generated docs and spec from the published package
- run cargo-deny in security workflow and drop duplicate audit job
- *(deps)* Update rust patch updates
- pin accepted ergonomic wrapper revision
- verify pinned wrapper checkout in fixtures
- check generated clients against langfuse-ergonomic
- exercise validated patch identity checks
- validate generation before publishing
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates

## [0.15.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.14.0...v0.15.0) - 2026-10-03

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.24.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.23.0
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.25.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate bon to 3.10.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.22.0
- update generated client from latest OpenAPI spec

## [0.14.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.13.1...v0.14.0) - 2026-08-13

### Fixed

- *(generate)* strip OpenAPI 3.1 const keyword during normalization

### Other

- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.11
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio to 1.53.0
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.23.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update actions/cache action to v6
- *(deps)* Update rust patch updates to 3.9.3
- *(deps)* Update github-actions to v7
- *(deps)* Update rust patch updates to 3.9.2
- *(deps)* Update rust patch updates to ^0.4.45
- *(deps)* Update rust minor updates to ^3.21.0
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate reqwest to ^0.13.4
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.13.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.13.0...v0.13.1) - 2026-05-19

### Other

- rename deprecated app-id to client-id in create-github-app-token

## [0.13.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.12.0...v0.13.0) - 2026-05-18

### Other

- *(deps)* Update Rust crate serde_with to ^3.20.0
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.22.0
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate reqwest to ^0.13.3
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.10
- update generated client from latest OpenAPI spec
- automerge core dependency updates
- *(deps)* Update Rust crate tokio to 1.52.1
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update actions/github-script action to v9
- update generated client from latest OpenAPI spec

## [0.12.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.11.0...v0.12.0) - 2026-04-09

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio to 1.51.0
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.21.0
- update generated client from latest OpenAPI spec
- *(deps)* Update rust minor updates
- *(deps)* Update actions/create-github-app-token action to v3
- *(deps)* Update Rust crate bon to 3.9.1
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.11.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.10.0...v0.11.0) - 2026-03-05

### Fixed

- normalize invalid float integer schema before generation

### Other

- update generated client from latest OpenAPI spec
- enable bot-driven auto-merge for generated PRs

## [0.10.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.9.0...v0.10.0) - 2026-02-23

### Other

- *(deps)* Update Rust crate bon to 3.9.0
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.20.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.9.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.8.0...v0.9.0) - 2026-02-09

### Fixed

- preserve curated Cargo.toml entries during generation merge

### Other

- update generated client from latest OpenAPI spec

## [0.8.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.7.1...v0.8.0) - 2026-02-09

### Other

- *(deps)* Update rust patch updates
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.19.0
- Fix reqwest 0.13 feature flags
- *(deps)* Update rust minor updates
- *(deps)* Update rust patch updates
- align branch protection MSRV check
- bump MSRV to 1.88
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.18.0
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec

### Other

- bump MSRV to 1.88.0 to align with bon/darling requirements

## [0.7.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.7.0...v0.7.1) - 2025-12-15

### Other

- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate reqwest to ^0.12.25
- *(deps)* Update github-actions
- update generated client from latest OpenAPI spec

## [0.7.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.6.1...v0.7.0) - 2025-12-04

### Other

- *(deps)* Update Rust crate serde_with to ^3.16.1
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update actions/checkout action to v6

## [0.6.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.6.0...v0.6.1) - 2025-11-18

### Other

- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.16.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- preserve per-section dependency versions (genai-a0b8)
- preserve deps during client generation (genai-a0b8)

## [0.6.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.5.0...v0.6.0) - 2025-11-02

### Added

- add bon builder post processing

### Other

- *(deps)* Update rust minor updates
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.17.0
- *(deps)* Update rust patch updates
- improve dependency version clarity and renovate config (genai-rs-10)
- update MSRV to 1.83 for icu crates compatibility (genai-rs-43)
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* disable Cargo.lock-only updates from Renovate
- release version 0.5.0
- Regenerate client with reqwest-middleware support
- Add reqwest-middleware support to client generation
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- install clippy and rustfmt for generator workflow
- release version 0.3.1
- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.16.0
- remove decorative emoji from README
- *(deps)* migrate config renovate.json5
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.9
- *(deps)* Update github-actions
- align renovate config with library defaults
- replace legacy assistant guide with automation guide

## [0.5.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.4.0...v0.5.0) - 2025-10-12

### Other

- Regenerate client with reqwest-middleware support
- Add reqwest-middleware support to client generation
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- install clippy and rustfmt for generator workflow

## [0.4.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.3.0...v0.4.0) - 2025-10-02

### Added

- add bon builder post processing

### Other

- *(deps)* Update openapitools/openapi-generator-cli Docker tag to v7.16.0
- remove decorative emoji from README
- *(deps)* migrate config renovate.json5
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.9
- *(deps)* Update github-actions
- align renovate config with library defaults
- replace***REMOVED*** with ***REMOVED***

## [0.3.0](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.7...v0.3.0) - 2025-09-19

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- align workflows with openai-client-base

## [0.2.7](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.6...v0.2.7) - 2025-09-12

### Added

- reorganize GitHub workflows by tool

### Fixed

- fix doc test failures in README examples
- update branch protection rules for new job names

### Other

- temporarily allow force pushes to rewrite author metadata
- fix duplicate 'script' key in generate-client workflow
- enforce App-only auth in generate-client and release-plz; remove PAT fallback
- update required checks to consolidated names
- inline reusable workflows into CI/Dependencies/Security and remove -common files
- consolidate automated and regular CI; run audit in main CI; remove automated-only workflows
- update generated client from latest OpenAPI spec
- robust App/PAT selection without GITHUB_TOKEN; avoid secret refs in if; continue-on-error for app token step
- remove GITHUB_TOKEN fallback to ensure PR events trigger via App/PAT only
- use GitHub App token with fallback; ensure PR events trigger checks
- *(generate)* remove unsupported update-branch input; update PR branch via pulls.updateBranch API
- *(generate)* always run create-pull-request with base=main + update-branch=true; remove update-automated-prs workflow
- update automated PR branches using pulls.updateBranch instead of merge-branch action
- auto-update automated/* PR branches from main on PR events and push
- *(security)* remove reserved GITHUB_TOKEN from reusable workflow_call; use github.token in cargo-audit
- use github.head_ref in skip conditions to avoid push-event context errors
- fix push-event condition by coalescing missing pull_request fields in if expressions
- *(pre-commit)* drop trufflehog args; use upstream hook defaults
- *(renovate)* use branchPrefix automated/renovate/ and add 'automated' label for CI routing
- adopt automated/* + automated label routing; rename to CI/Dependencies (Automated PRs); set release-plz pr_branch_prefix; update nightly branch
- align on single 'automated' label; remove 'bot' label usage
- unify bot branch prefix (bot/*); route bot/release-plz/renovate PRs to bot CI; add labels
- *(bot-prs)* trigger based on branch name only (release-plz*, auto/update-generated-client)
- run bot PR checks for release-plz branches; skip normal CI/deps/security for release-plz to avoid duplicates
- *(bot-prs)* set job names to match required status contexts
- *(bot-prs)* skip gitleaks on pull_request_target (not supported)
- *(bot-prs)* inline security jobs under CI workflow and remove separate security-bot-prs; fix failing run
- *(security-bot-prs)* simplify condition to head ref match
- *(generate)* lighten verification; rely on PR CI for build/test; update PR messaging
- avoid double-running on auto/update-generated-client by skipping normal PR jobs
- set required status contexts to job-based names (reusable workflows)
- *(bot-prs)* trigger on app/github-actions + restrict to auto/update-generated-client
- reuse common workflows; enable checks on bot PRs; align required status checks
- require conversation resolution on main
- fix topics format and branch protection (min supported) for Settings app

### Security

- schedule-only; keep cargo audit gating in CI
- remove PR-time TruffleHog; keep GH Secret Scanning + Push Protection and pre-commit
- drop gitleaks; enable GH Secret Scanning + Push Protection; add pre-commit TruffleHog; require TruffleHog status

## [0.2.6](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.5...v0.2.6) - 2025-08-30

### Other

- add crate-level documentation from README

## [0.2.5](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.4...v0.2.5) - 2025-08-30

### Added

- configure Renovate to manage OpenAPI Generator Docker tag

## [0.2.4](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.3...v0.2.4) - 2025-08-30

### Added

- enhance security hygiene
- add comprehensive CI hardening
- add deterministic codegen with Docker support

### Fixed

- correct TruffleHog configuration for push events
- add GITLEAKS_LICENSE to secrets scan workflow
- update deny.toml to version 2 format and fix license allowlist
- remove unused dev-dependencies
- ensure all code is formatted after generation
- formatting issues
- deduplicate security checks between CI and Security workflows
- update nightly workflow to use Docker instead of npm

### Other

- improve Renovate configuration organization
- remove unnecessary actions-permissions.md
- update README generation section to reflect current script
- improve README with clear guidance and platform notes
- add caching to speed up CI
- remove CODEGEN.md as requested
- always use Docker for generation, remove npm option
- unify generation script with Docker support
- use official OpenAPI Generator Docker image

## [0.2.3](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.2...v0.2.3) - 2025-08-29

### Other

- use wildcard version in README installation example

## [0.2.2](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.1...v0.2.2) - 2025-08-29

### Added

- add comparison link to release-plz PR template
- add debug logging to diagnose workflow triggering issues
- add manual dispatch support to skip-ci workflow
- implement release-plz status check bypass with dual merge options
- configure auto-merge for release-plz PRs
- add GitHub release and PR body templates to release-plz
- add GitHub settings configuration ([#29](https://github.com/genai-rs/langfuse-client-base/pull/29))

### Fixed

- remove duplicate changelog content
- correct release-plz template variables
- enable rebase merge for linear history ([#32](https://github.com/genai-rs/langfuse-client-base/pull/32))

### Other

- remove custom skip-ci system, use admin override instead
- rename label from 'release-plz' to 'skip-ci'

## [0.2.1](https://github.com/genai-rs/langfuse-client-base/compare/v0.2.0...v0.2.1) - 2025-08-29

### Added

- store OpenAPI spec locally and optimize generation ([#26](https://github.com/genai-rs/langfuse-client-base/pull/26))

### Fixed

- sync Cargo.toml version with crates.io ([#27](https://github.com/genai-rs/langfuse-client-base/pull/27))
- revert manual version bump to let release-plz handle it ([#24](https://github.com/genai-rs/langfuse-client-base/pull/24))

## [0.2.0] - 2025-01-29

### Breaking Changes
- Upgraded MSRV from 1.75.0 to 1.82.0 (requires Rust 1.82+)
- Upgraded reqwest from 0.11 to 0.12
- Enabled changelog generation in release-plz

### Added
- Basic usage example demonstrating environment variable configuration
- CODEOWNERS file for repository governance
- Security audit job in CI workflow
- Cargo.lock generation in CI for security audits
- MSRV badge in README

### Fixed
- CI workflow to generate Cargo.lock for security audit

### Documentation
- Improved README with environment variable configuration examples
- Added self-hosted instance configuration example

## [0.1.1] - 2025-01-28

### Changed
- Repository detached from upstream fork
- Simplified repository structure for auto-generated code only

### Added
- Automated nightly OpenAPI client generation workflow
- GitHub Actions CI with multi-version testing (stable, beta, MSRV)
- release-plz integration for automated releases

### Fixed
- release-plz.toml configuration structure

## [0.1.0] - 2025-01-28

### Added
- Initial release of auto-generated Langfuse OpenAPI client
- Complete API coverage from OpenAPI specification
- Async/await support with Tokio
- Choice of TLS backend (rustls or native-tls)
- Strong typing with serde

[Unreleased]: https://github.com/genai-rs/langfuse-client-base/compare/v0.2.1...HEAD
[0.2.1]: https://github.com/genai-rs/langfuse-client-base/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/genai-rs/langfuse-client-base/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/genai-rs/langfuse-client-base/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/genai-rs/langfuse-client-base/releases/tag/v0.1.0
