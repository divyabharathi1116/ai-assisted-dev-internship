# Keyboard Navigation Testing Checklist

Use this checklist when testing `http://localhost:8001` with **only your keyboard** (no mouse):

| # | Keyboard Test | Expected Behaviour | Automated JS Check / Manual Status |
|---|---|---|---|
| 1 | Press `Tab` from page top | `"Skip to registration form"` link becomes visible at top-left | Styled in `style.css` — **Manual browser verify** |
| 2 | Press `Enter` on skip link | Focus jumps directly into `#main-content` | Markup wired — **Manual browser verify** |
| 3 | Press `Tab` through form inputs (`Full Name`, `Student Email`, `Department`, `Study Mode`, `Submit`, `Clear Form`) | Every element shows a clear `3px solid #1d4ed8` focus outline | Styled with `:focus-visible` — **Manual browser verify** |
| 4 | Use `ArrowUp`/`ArrowDown` inside `Study Mode` radio buttons | Switches between `Full-Time` and `Part-Time` | Native `<input type="radio">` — **Manual browser verify** |
| 5 | Press `Enter` on `Submit Registration` with blank fields | Inline errors display (`validateRegistrationForm` verified in Node.js) and focus moves to `Full Name` | JS logic verified (`PASS`); DOM focus **Manual browser verify** |
| 6 | Fill valid details and press `Enter` | Green success banner appears via `aria-live="polite"` | JS logic verified (`PASS`); DOM banner **Manual browser verify** |
