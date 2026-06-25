/**
 * Single source of truth for "what actually exists today" on the status
 * page. Keeping this as typed data (instead of free prose duplicated in the
 * README) makes it possible to assert in a test that no component claims
 * a status it hasn't earned.
 */
export type ComponentStatus = "implemented" | "in-progress" | "planned" | "deferred";

export interface ComponentStatusEntry {
  readonly name: string;
  readonly status: ComponentStatus;
  readonly note: string;
}

export const componentStatuses: readonly ComponentStatusEntry[] = [
  { name: "apps/web-nextjs", status: "in-progress", note: "Scaffold only — strict TS, lint, test wiring. No domain UI yet." },
  { name: "services/control-plane-dotnet", status: "in-progress", note: "Scaffold only — health endpoint, no domain logic yet." },
  { name: "services/ai-analysis-python", status: "in-progress", note: "Scaffold only — health endpoint, no extraction logic yet." },
  { name: "services/procurement-ingestion-java", status: "planned", note: "Introduced Month 2. See its README for scope." },
  { name: "packages/scoring-engine", status: "in-progress", note: "Eligibility-gate types defined; rule implementations land with Phase 0." },
  { name: "packages/evaluation-harness", status: "in-progress", note: "Schema + runner foundation; full case set lands with Phase 0." },
  { name: "Phase 0 qualification path", status: "planned", note: "Next implementation ticket — see CHANGELOG.md / README roadmap." }
];

export const statusLabel: Record<ComponentStatus, string> = {
  implemented: "Implemented",
  "in-progress": "In progress",
  planned: "Planned",
  deferred: "Deferred"
};
