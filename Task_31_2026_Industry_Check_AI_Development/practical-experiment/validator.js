/**
 * Lightweight webhook payload contract validator.
 * Practice exercise for REST/webhook validation & automated CI checks.
 */

const ALLOWED_EVENTS = ["task.created", "task.completed", "alert.triggered"];

function validateWebhookPayload(payload) {
  const errors = [];

  if (!payload || typeof payload !== "object" || Array.isArray(payload)) {
    return { valid: false, errors: ["Payload must be a JSON object."] };
  }

  if (typeof payload.event !== "string" || !ALLOWED_EVENTS.includes(payload.event)) {
    errors.push("Invalid or unsupported event type.");
  }

  if (typeof payload.source !== "string" || payload.source.trim().length === 0) {
    errors.push("Source name is required.");
  }

  if (
    typeof payload.timestamp !== "string" ||
    Number.isNaN(Date.parse(payload.timestamp))
  ) {
    errors.push("Valid ISO timestamp is required.");
  }

  return { valid: errors.length === 0, errors };
}

module.exports = { ALLOWED_EVENTS, validateWebhookPayload };
