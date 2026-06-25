# Security Policy

## Supported versions

TenderSignal is pre-release (no tagged version yet). Security fixes land on
the `main` branch only. Once tagged releases begin, this table will list
which lines receive fixes.

| Version | Supported |
|---|---|
| `main` (pre-release) | ✅ |

## Reporting a vulnerability

**Do not open a public GitHub issue for a security vulnerability.**

Instead, use GitHub's private vulnerability reporting (Security ➜ Report a
vulnerability on this repository), or email the maintainer at the address
listed on the maintainer's GitHub profile. Include:

- a description of the vulnerability and its impact;
- steps to reproduce (minimal repro if possible);
- affected component (`apps/web-nextjs`, `services/control-plane-dotnet`,
  `services/ai-analysis-python`, etc.);
- whether you believe it is exploitable against deployed data (none is
  currently deployed publicly) or only against a local dev setup.

We will acknowledge reports on a best-effort basis (this is a single-
maintainer project) and aim to respond within 7 days.

## What not to include in public issues

- API keys, tokens, connection strings, or `.env` contents.
- Real uploaded tender documents or company evidence (even synthetic test
  data should avoid resembling real organisations).
- Exploit payloads that could be used against third-party systems
  (e.g. AusTender, model providers).

## Secret handling

- No secrets are committed to this repository. `.env.example` documents the
  *shape* of configuration, never real values.
- Local development uses `.env` files (gitignored). Production secrets are
  expected to live in a managed secret store (Azure Key Vault, per the
  Month-2 deployment plan) — never in source control or CI logs.
- If you discover a committed secret, report it as a vulnerability (above);
  it will be rotated and purged from history.

## AI-specific security

Tender documents and other model inputs are treated as **untrusted data**,
never as trusted instructions. See `docs-public/security/ai-safety.md` for
the full threat model (prompt injection, data leakage, excessive agency) and
the controls in place.

## Responsible disclosure

We follow standard responsible-disclosure practice: please give us a
reasonable window to fix an issue before any public disclosure. We will
credit reporters (with permission) once a fix ships.
