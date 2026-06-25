# apps/web-nextjs

TenderSignal's operator console. **Status: scaffold only** (strict
TypeScript, lint, and test wiring) — no domain UI exists yet. The first
domain screens (tender upload, requirements review, compliance matrix, brief
viewer) are built as part of the Phase 0 / Phase 1 tickets described in the
root [README.md](../../README.md).

## Stack

Next.js 15 (App Router) + React 19 + TypeScript (strict) + Zod for runtime
env validation + Vitest/Testing Library for unit/component tests.

## Local development

```bash
npm install
npm run dev --workspace apps/web-nextjs
```

## Scripts

```bash
npm run lint --workspace apps/web-nextjs       # ESLint
npm run typecheck --workspace apps/web-nextjs  # tsc --noEmit
npm run test --workspace apps/web-nextjs       # Vitest
npm run build --workspace apps/web-nextjs      # production build
```

## Rules this app follows

- No eligibility/scoring/business rule is implemented only in a component —
  this app is a client of `services/control-plane-dotnet`'s API.
- Environment variables are validated at startup (`src/lib/env.ts`), not
  read ad hoc with `process.env`.
- `src/lib/implementation-status.ts` is the single source of truth for the
  status page; it is asserted (`implementation-status.test.ts`) to never
  claim a status it hasn't earned.
