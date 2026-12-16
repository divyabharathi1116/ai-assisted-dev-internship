"""Human-in-the-loop changelog review helper (approve, edit, or reject)."""


def parse_changelog_entries(markdown_text):
    """Extract bullet lines ('- ...') alongside non-bullet lines."""
    entries = []
    for line in (markdown_text or "").splitlines():
        if line.startswith("- "):
            entries.append(line)
    return entries


def review_entries_interactive(markdown_text, input_fn=input, print_fn=print):
    """Allow a human reviewer to approve, edit, or reject each changelog bullet."""
    output_lines = []
    accepted = 0
    edited = 0
    rejected = 0

    for line in (markdown_text or "").splitlines():
        if not line.startswith("- "):
            output_lines.append(line)
            continue

        print_fn(f"\nEntry: {line}")
        decision = input_fn("Approve (a), Edit (e), or Reject (r)? [a/e/r]: ").strip().lower()

        if decision in ("", "a"):
            output_lines.append(line)
            accepted += 1
        elif decision == "e":
            replacement = input_fn("Enter revised bullet text (without '- '): ").strip()
            if replacement:
                output_lines.append(f"- {replacement}")
                edited += 1
            else:
                print_fn("Empty edit ignored; entry rejected.")
                rejected += 1
        elif decision == "r":
            rejected += 1
        else:
            print_fn("Unrecognized option; keeping entry for safety.")
            output_lines.append(line)
            accepted += 1

    final_decision = input_fn("\nAccept final changelog draft? (yes/no): ").strip().lower()
    approved = final_decision in ("yes", "y")

    reviewed_text = "\n".join(output_lines).rstrip() + "\n"
    return {
        "approved": approved,
        "text": reviewed_text,
        "accepted_count": accepted,
        "edited_count": edited,
        "rejected_count": rejected,
    }
