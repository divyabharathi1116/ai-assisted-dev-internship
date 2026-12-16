const test = require("node:test");
const assert = require("node:assert/strict");
const { validateWebhookPayload } = require("./validator");

test("accepts valid webhook payload", () => {
  const result = validateWebhookPayload({
    event: "task.created",
    source: "github-ci",
    timestamp: "2026-12-16T09:00:00Z",
  });
  assert.equal(result.valid, true);
  assert.deepEqual(result.errors, []);
});

test("rejects unknown event type", () => {
  const result = validateWebhookPayload({
    event: "user.deleted",
    source: "github-ci",
    timestamp: "2026-12-16T09:00:00Z",
  });
  assert.equal(result.valid, false);
  assert.ok(result.errors.includes("Invalid or unsupported event type."));
});

test("rejects empty source and invalid timestamp", () => {
  const result = validateWebhookPayload({
    event: "alert.triggered",
    source: "   ",
    timestamp: "not-a-date",
  });
  assert.equal(result.valid, false);
  assert.equal(result.errors.length, 2);
});

test("rejects non-object payload", () => {
  const result = validateWebhookPayload(["not", "an", "object"]);
  assert.equal(result.valid, false);
  assert.deepEqual(result.errors, ["Payload must be a JSON object."]);
});
