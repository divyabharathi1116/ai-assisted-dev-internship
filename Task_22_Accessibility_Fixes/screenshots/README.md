# Screenshots – Accessible Student Registration Page

Save real screenshots of the registration page and browser accessibility audits here.

## How to Capture Real Screenshots
1. Start a local server inside `Task_22_Accessibility_Fixes`:
   ```powershell
   py -m http.server 8001
   ```
2. Open `http://localhost:8001` in Google Chrome.
3. Open **Chrome DevTools (`F12`) → Lighthouse → Accessibility** and run an audit.
4. Capture screenshots of:
   - The Lighthouse Accessibility report score and findings.
   - The keyboard focus ring (`Tab` navigation) and error validation banner on the registration form.
5. Press `Win + Shift + S` and save the images inside this `screenshots/` folder.
