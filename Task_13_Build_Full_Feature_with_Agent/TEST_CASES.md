# Test Cases – Student Resource Finder

All 7 test cases below were verified against `data/resources.json` (10 fictional resources) and `filterResources()` in `script.js` using Node.js `v20.18.0`, plus `node --check script.js`.

| # | Test Scenario | Inputs (`query`, `category`, `difficulty`) | Expected Result | Actual Observed Result | Status |
|---|---|---|---|---|---|
| 1 | **Normal search** | `("python", "all", "all")` | Returns the 2 Python resources | Returned `2` matches | Passed |
| 2 | **Search with no matching results** | `("quantum-computing", "all", "all")` | Returns `0` matches (UI shows empty-state banner) | Returned `0` matches | Passed |
| 3 | **Category filter** | `("", "SQL & Databases", "all")` | Returns the 2 SQL & Databases resources | Returned `2` matches | Passed |
| 4 | **Difficulty filter** | `("", "all", "Beginner")` | Returns the 4 Beginner resources | Returned `4` matches | Passed |
| 5 | **Search combined with filters** | `("join", "SQL & Databases", "Intermediate")` | Returns `Mastering SQL JOIN and GROUP BY` | Returned `Mastering SQL JOIN and GROUP BY` | Passed |
| 6 | **Clear filters** | Reset to `("", "all", "all")` | Returns all 10 resources | Returned `10` matches | Passed |
| 7 | **Empty search input** | `("   ", "all", "all")` | Whitespace-trimmed empty query returns all 10 resources | Returned `10` matches | Passed |

## Verification Command Executed
```powershell
node --check script.js
node -e "const assert = require('assert'), fs = require('fs'), { filterResources } = require('./script.js'), r = JSON.parse(fs.readFileSync('data/resources.json', 'utf8')); assert.strictEqual(filterResources(r, 'python', 'all', 'all').length, 2); assert.strictEqual(filterResources(r, 'quantum-computing', 'all', 'all').length, 0); assert.strictEqual(filterResources(r, '', 'SQL & Databases', 'all').length, 2); assert.strictEqual(filterResources(r, '', 'all', 'Beginner').length, 4); assert.strictEqual(filterResources(r, 'join', 'SQL & Databases', 'Intermediate')[0].title, 'Mastering SQL JOIN and GROUP BY'); assert.strictEqual(filterResources(r, '', 'all', 'all').length, 10); assert.strictEqual(filterResources(r, '   ', 'all', 'all').length, 10); console.log('ALL 7 TESTS PASSED');"
```
