# What I Learned – Accessibility Auditing with AI

1. **Avoid unnecessary ARIA:** Native HTML5 elements (`<header>`, `<main>`, `<label>`, `<fieldset>`, `<button>`) provide accessibility out of the box—adding redundant ARIA like `role="main"` is unnecessary.
2. **Decorative vs. meaningful images:** Meaningful SVGs/images need descriptive titles/alt text, while purely decorative dividers should use empty `alt=""` so screen readers skip them.
3. **Automated checkers and AI both have blind spots:** Only manual keyboard testing (`Tab`, `Enter`, focus-on-error) and real browser tools (Lighthouse / axe) confirm the actual user experience.
