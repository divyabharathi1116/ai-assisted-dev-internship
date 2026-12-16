# AI vs. Accessibility Tool Comparison

| Category | Finding / Check | AI Reviewer | Lighthouse / axe | Final Classification |
|---|---|---|---|---|
| **Confirmed Issues** | Missing `<label for>`, poor contrast, missing `alt`, skipped `<h1>`→`<h4>`, missing `:focus-visible`, non-semantic button | Flagged all 6 | *(Pending browser run)* | **Confirmed by code inspection & fixed** |
| **False Alarms** | Claimed `<main>` requires `role="main"` | Flagged | Not an issue (native `<main>` is an HTML5 landmark) | **False alarm (avoided unnecessary ARIA)** |
| **Missed by AI** | Initial AI fix forgot moving keyboard focus to the first invalid field when validation fails | Missed | Automated tools cannot verify dynamic focus management | **Caught by manual review & fixed in `script.js`** |
| **Missed by Automated Tools** | Whether `alt=""` vs descriptive `alt` is contextually appropriate, and logical `Tab` reading order | Checked partially | Automated checkers only check if `alt` attribute exists | **Needs manual keyboard & screen-reader check** |
| **Unverified Items** | Live rendered Lighthouse Accessibility score & axe browser DOM scan | Suggested | **Not yet run in Chrome DevTools** | **Unverified (pending manual browser run)** |
