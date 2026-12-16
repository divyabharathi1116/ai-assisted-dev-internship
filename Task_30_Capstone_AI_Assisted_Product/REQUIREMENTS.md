# Requirements Specification – Student Career Roadmap Advisor

## 1. Functional Requirements
1. **Home Page (`/`):** Introduce the tool and list recent saved student roadmaps from SQLite.
2. **Profile Form (`/advisor`):** Accept student name, Class 12 stream, Class 12 percentage (`0–100`), primary interest, and education budget preference.
3. **Input Validation:** Reject empty student names, names over 80 characters, invalid dropdown values, non-numeric marks, and percentages below `0` or above `100`.
4. **Rule-Based Roadmap Engine:** Map `(stream, interest)` pairs to structured degree options, entrance exams, target roles, core skills, and 3-stage timelines, with a safe fallback for cross-disciplinary combinations.
5. **Roadmap Persistence & View (`/roadmap/<id>`):** Store profiles and generated roadmaps in SQLite and render saved plans with an interactive skill progress checklist.
6. **Resource Directory (`/resources`):** Display free government and open learning links filterable by category.

## 2. Non-Functional Requirements
- **Beginner-Friendly Stack:** Python standard library + Flask + SQLite without external API keys.
- **Security:** Parameterized SQL queries only, `SECRET_KEY` read from environment variables, `.env` excluded in `.gitignore`.
- **Responsiveness:** Clean layout across desktop (`980px` container) and mobile (`<= 600px`) screens.
- **Transparency:** Clear disclaimer stating all recommendations are rule-based guidance.
