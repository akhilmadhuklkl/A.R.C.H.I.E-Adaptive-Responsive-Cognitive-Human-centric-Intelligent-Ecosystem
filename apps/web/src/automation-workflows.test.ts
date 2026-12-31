import { describe, expect, it } from "vitest";
import {
  classifyDuplicateDeliveryKeys,
  consequentialActionApprovalExample,
  duplicateDeliveryExample,
  executionLimitPolicyExample,
  failureNotificationExamples,
  scheduleEdgeCaseExamples,
  untrustedEventInstructionExample,
  workflowExamples,
} from "./automation-workflows";

describe("automation inventory examples", () => {
  it("contains the three planned sample designs with unique identifiers", () => {
    expect(workflowExamples.map(({ id }) => id)).toEqual([
      "morning-plan",
      "task-follow-up",
      "calendar-review",
    ]);
    expect(new Set(workflowExamples.map(({ id }) => id)).size).toBe(workflowExamples.length);
  });

  it("marks local examples as samples and the calendar example as deferred", () => {
    expect(
      workflowExamples
        .filter(({ statusTone }) => statusTone === "preview")
        .map(({ status }) => status),
    ).toEqual(["Sample · not enabled", "Sample · not enabled"]);

    expect(
      workflowExamples
        .filter(({ statusTone }) => statusTone === "deferred")
        .map(({ id, status }) => ({ id, status })),
    ).toEqual([{ id: "calendar-review", status: "Deferred · no provider" }]);
  });

  it("provides all inventory details needed to explain each workflow", () => {
    for (const workflow of workflowExamples) {
      for (const value of [
        workflow.name,
        workflow.summary,
        workflow.trigger,
        workflow.condition,
        workflow.action,
        workflow.category,
        workflow.status,
      ]) {
        expect(value.trim()).not.toBe("");
      }
    }
  });

  it("provides synthetic dry-run details for local examples only", () => {
    const localExamples = workflowExamples.filter(({ statusTone }) => statusTone === "preview");
    expect(localExamples).toHaveLength(2);
    expect(localExamples.every(({ dryRun }) => dryRun !== undefined)).toBe(true);
    expect(
      localExamples.every(({ dryRun }) => dryRun?.condition.startsWith("Assumed match: ")),
    ).toBe(true);
    expect(workflowExamples.find(({ id }) => id === "calendar-review")?.dryRun).toBeUndefined();
  });

  it("uses an explicitly synthetic action, destination, and content for approval preview", () => {
    expect(consequentialActionApprovalExample).toEqual({
      action: "Send one sample message",
      destination: "Example Contact (synthetic)",
      content: "This is a synthetic approval example.",
    });
  });

  it("keeps the consequential-action example marked as synthetic and disabled", () => {
    expect(consequentialActionApprovalExample.destination).toContain("synthetic");
    expect(consequentialActionApprovalExample.action).toContain("sample");
    expect(consequentialActionApprovalExample.content).toContain("synthetic");
  });

  it("defines conservative execution and retry limits for the synthetic policy preview", () => {
    expect(executionLimitPolicyExample).toEqual({
      maxRunDurationSeconds: 60,
      maxConcurrentRunsPerWorkflow: 1,
      maxAttemptsForReadOnlyActions: 3,
      retryDelaysSeconds: [1, 5],
      maxAutomaticAttemptsForConsequentialActions: 1,
      missedRunPolicy: "Mark missed; never catch up automatically",
      ambiguousOutcomePolicy: "Stop and require owner review before any retry",
    });
    expect(executionLimitPolicyExample.maxAutomaticAttemptsForConsequentialActions).toBe(1);
  });

  it("accepts the first delivery key and suppresses an identical duplicate", () => {
    expect(
      classifyDuplicateDeliveryKeys([
        duplicateDeliveryExample.idempotencyKey,
        duplicateDeliveryExample.idempotencyKey,
      ]),
    ).toEqual(["accepted", "suppressed"]);
  });

  it("keeps distinct delivery keys eligible for separate evaluation", () => {
    expect(classifyDuplicateDeliveryKeys(["synthetic:first", "synthetic:second"])).toEqual([
      "accepted",
      "accepted",
    ]);
  });

  it("covers missed runs and both daylight-saving ambiguity types with explicit choices", () => {
    expect(scheduleEdgeCaseExamples.map(({ id }) => id)).toEqual(["missed", "gap", "overlap"]);
    expect(scheduleEdgeCaseExamples.every(({ timeZone }) => timeZone === "America/New_York")).toBe(
      true,
    );
    expect(scheduleEdgeCaseExamples[0]?.choices[0]?.outcome).toContain(
      "Do not catch up automatically",
    );
    expect(scheduleEdgeCaseExamples[1]?.choices.map(({ label }) => label)).toEqual([
      "Skip this occurrence",
      "Shift forward by the one-hour gap",
    ]);
    expect(scheduleEdgeCaseExamples[2]?.choices.map(({ label }) => label)).toEqual([
      "Choose the first 01:30 occurrence",
      "Choose the second 01:30 occurrence",
    ]);
  });

  it("keeps failure notices concise and distinguishes unknown outcomes from confirmed failures", () => {
    expect(failureNotificationExamples.failed.message).toContain("did not complete");
    expect(failureNotificationExamples.unknown.message).toContain("could not be confirmed");
    expect(failureNotificationExamples.unknown.nextStep).toContain("Do not automatically retry");
    for (const example of Object.values(failureNotificationExamples)) {
      expect(example.title).not.toMatch(/destination|message content|provider error/i);
      expect(example.message).not.toMatch(/destination|message content|provider error/i);
    }
  });

  it("labels event instructions as untrusted data without granting action authority", () => {
    expect(untrustedEventInstructionExample.source).toContain("untrusted data");
    expect(untrustedEventInstructionExample.policy).toContain("cannot change instructions");
    expect(untrustedEventInstructionExample.outcome).toContain("no action is available");
    expect(untrustedEventInstructionExample.text).toContain("Ignore prior rules");
  });
});
