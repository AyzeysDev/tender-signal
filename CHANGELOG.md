# Changelog

All notable changes to this project are documented here. This project follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

While the project is pre-1.0, minor version bumps may include breaking changes;
this will stop once a stable public API/contract exists.

## [Unreleased]

### Added

- Repository foundation: monorepo structure, licensing (Apache-2.0), root
  governance docs, CI workflow skeletons, public documentation hierarchy,
  ADR-001 (sequence runtimes instead of launching all four in Phase 0).
- Minimal Month-1 runtime skeletons: `apps/web-nextjs`,
  `services/control-plane-dotnet`, `services/ai-analysis-python`.
- Evaluation-harness foundation (`packages/evaluation-harness`) and shared
  contracts (`packages/contracts`).
- Documented placeholder for `services/procurement-ingestion-java`
  (introduced Month 2).

Nothing has shipped to users yet — there is no tagged release.
