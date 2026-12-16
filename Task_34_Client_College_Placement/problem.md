# Problem Statement – 900-Student College Placement Cell

## Client Situation
A college placement office manages **900 final-year students** across multiple engineering departments using **12 separate Excel/Google spreadsheets** (department sheets, backlog lists, resume trackers, and company attendance tabs).

## Operational Pain Points
1. **Hours Lost Per Drive:** Preparing a verified company shortlist requires manually VLOOKUP-merging multiple spreadsheets, checking backlogs, and removing duplicate or outdated CGPAs.
2. **Risk of Unverified Student Edits:** Allowing students to edit a shared form without separating academic verification risks accidental or unverified CGPA/backlog claims reaching recruiters.
3. **Attendance & Recruiter Export Delays:** Tracking `REGISTERED`, `ATTENDED`, and `ABSENT` statuses manually leads to slow post-drive reporting.

## Honest Time & Admin Cost Formula (No Invented Salary/Rupee Figures)
Because recruiter package averages and staff salaries were not provided in the brief, no synthetic INR losses are invented. Placement coordinators can calculate their baseline using:
- **Semester Manual Shortlisting Hours:** `Drives_Per_Semester * Spreadsheets_Merged * Avg_Merge_Hours_Per_Sheet`
- **Administrative Labor Cost (INR):** `Semester_Manual_Shortlisting_Hours * Staff_Hourly_Cost_INR`
- **Eligible-Student Error Risk:** Count of unverified or inconsistent records discovered during company verification audits.

## Target Outcome
- Reduce company shortlist generation from hours of spreadsheet merging to **`< 10 minutes`** (`< 1 second` in SQLite once student profiles are staff-verified).
