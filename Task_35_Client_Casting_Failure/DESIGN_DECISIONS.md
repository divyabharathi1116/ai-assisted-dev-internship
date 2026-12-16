# Design Decisions – Task 35

## Decision 1: Magic-Byte Inspection + UUID Renaming vs Filename-Extension Check Only
- **Choice:** Inspect leading binary headers (`PNG`/`JPEG`), enforce `<= 2 MB`, and rename saved images to `uuid4().hex`.
- **Alternative:** Check only `filename.endswith(".png")` and keep original uploaded filenames.
- **Trade-off:** Slightly extra file validation logic in `claim_service.py`, in exchange for blocking spoofed `.html`/`.exe` uploads and path-traversal attacks cleanly.

## Decision 2: Linking Claims to Existing `pattern_code` & `heat_number` vs Generic Free-Text Notes
- **Choice:** Foreign-key relationship from every warranty claim to a structured foundry batch (`casting_batches`).
- **Alternative:** Letting field staff type heat/pattern names inside a single notes box.
- **Trade-off:** Requires batches to exist before claim entry, but guarantees reliable pattern-wise cost rollups so engineers don't needlessly scrap healthy foundry fixtures.
