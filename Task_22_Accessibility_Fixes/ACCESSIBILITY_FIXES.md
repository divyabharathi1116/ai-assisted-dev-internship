# Accessibility Fixes Applied

All genuine issues from the audit have been fixed in `index.html`, `style.css`, and `script.js`:

1. **Proper Form Labels & Fieldsets (`index.html`):**
   - Linked `<label for="...">` to `#fullName`, `#studentEmail`, and `#department`.
   - Grouped study mode radio buttons inside `<fieldset>` + `<legend>Study Mode *</legend>`.
2. **Semantic HTML & Skip Link (`index.html`):**
   - Added `<a class="skip-link" href="#main-content">Skip to registration form</a>`.
   - Used `<header>`, `<main>`, `<section>`, `<form>`, and native `<button>` controls without redundant ARIA roles.
3. **Fixed Heading Hierarchy (`index.html`):**
   - Ordered headings cleanly: `<h1>` (page title) → `<h2>` (`Registration Details`, `Need Help?`) → `<h3>` (`Support Hours`).
4. **Meaningful vs. Decorative Graphics (`index.html`):**
   - Added `<title id="logoTitle">Northbridge Student Portal Crest</title>` and `role="img" aria-labelledby="logoTitle"` on the crest SVG.
   - Set `alt=""` on the decorative horizontal divider `<img>` so screen readers skip it.
5. **Color Contrast (`style.css`):**
   - Used dark high-contrast text (`#0f172a` and `#334155` on `#ffffff`), white text on `#0f172a` / `#1d4ed8`, and `#b91c1c` for validation errors.
6. **Visible Focus & Keyboard Validation (`style.css`, `script.js`):**
   - Added `outline: 3px solid #1d4ed8; outline-offset: 2px;` using `:focus-visible`.
   - Linked error messages via `aria-describedby`, toggled `aria-invalid="true"`, announced status updates with `aria-live="polite"`, and moved focus to the first invalid field on failed submit.
