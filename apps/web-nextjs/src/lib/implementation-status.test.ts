import { describe, expect, it } from "vitest";
import { componentStatuses, statusLabel } from "./implementation-status";

describe("componentStatuses", () => {
  it("never claims a component is implemented without a non-empty note", () => {
    for (const entry of componentStatuses) {
      expect(entry.note.length).toBeGreaterThan(0);
    }
  });

  it("only uses statuses that have a display label", () => {
    for (const entry of componentStatuses) {
      expect(Object.keys(statusLabel)).toContain(entry.status);
    }
  });

  it("does not yet claim anything is fully implemented", () => {
    // Honesty guardrail for this pre-Phase-0 foundation commit: if this
    // starts failing, it's because something really was implemented —
    // update the entry's note accordingly, don't just relax this test.
    expect(componentStatuses.some((e) => e.status === "implemented")).toBe(false);
  });
});
