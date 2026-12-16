# AI Accessibility Audit (Initial Page Review)

An AI reviewer inspected the initial intentionally flawed version of the Student Registration Page before fixes were applied.

| # | AI Finding | Element Involved | Why It Affects Accessibility | Suggested Fix | Verification Status |
|---|---|---|---|---|---|
| 1 | Missing `<label>` elements (relied on `placeholder` only) | `<input>` and `<select>` fields | Screen readers cannot announce field purpose reliably when placeholders disappear on typing. | Add `<label for="...">` linked to each control's `id`. | **Confirmed & Fixed** |
| 2 | Low text and placeholder contrast (`#9ca3af` on `#ffffff`) | Labels, hints, muted helper text | Fails WCAG 2.1 AA minimum 4.5:1 contrast ratio, hurting low-vision users. | Darken text (`#0f172a`, `#334155`) and error red (`#b91c1c`). | **Confirmed & Fixed** |
| 3 | Missing `alt` text on images/logo | Campus crest & divider `<img>` | Screen readers read raw filenames or skip context for meaningful graphics. | Add `<title>` + `role="img"` on logo SVG; set `alt=""` on decorative divider `<img>`. | **Confirmed & Fixed** |
| 4 | Skipped heading hierarchy (`<h1>` → `<h4>`) | Section headings | Screen reader users navigating by headings expect logical nesting (`h1` → `h2` → `h3`). | Fix headings to `h1` → `h2` → `h3`. | **Confirmed & Fixed** |
| 5 | Non-keyboard-friendly clickable `<div>` & `outline: none` | Submit control and `:focus` CSS | Keyboard-only users cannot reach or activate `<div onclick>` or see where focus is without focus rings. | Use native `<button type="submit">` and add `:focus-visible` outlines (`3px solid #1d4ed8`). | **Confirmed & Fixed** |
| 6 | Icon-only reset control without accessible name | Reset button | Screen readers announce only "button" without explaining what it does. | Use clear text button `"Clear Form"` (`<button type="reset">`). | **Confirmed & Fixed** |
| 7 | Claimed `<main>` needs `role="main"` | `<main>` landmark | `<main>` already has an implicit landmark role in HTML5; adding `role="main"` is redundant. | Do not add unnecessary ARIA where native HTML5 suffices. | **False Alarm (Ignored)** |
| 8 | Suggested verifying contrast and focus order in live Chrome Lighthouse | Overall page | Automated CSS values should still be checked in a real rendered browser. | Run Chrome DevTools Lighthouse Accessibility check locally. | **Unverified (Pending Browser Run)** |
