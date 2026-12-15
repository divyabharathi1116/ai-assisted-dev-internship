# User Stories – Student Task Planner

1. **Add Tasks:**  
   *As a student, I want to add tasks so that I can manage my study activities.*  
   - **Acceptance:** Submitting a task title with priority and due date saves it to SQLite with status `Pending` and displays it on the page.

2. **Update Progress:**  
   *As a student, I want to update task status so that I can track my progress.*  
   - **Acceptance:** Selecting `In Progress` or `Completed` for a task updates its status in the database immediately.

3. **Filter Pending Work:**  
   *As a student, I want to filter tasks so that I can find pending work.*  
   - **Acceptance:** Choosing `Pending` (or `In Progress` / `Completed`) shows only tasks matching that status.

4. **Prioritize & Schedule:**  
   *As a student, I want to set task priority and a due date so that I finish urgent assignments first.*  
   - **Acceptance:** Tasks clearly display `High`, `Medium`, or `Low` priority badges and their due dates.

5. **Clean Up Finished Tasks:**  
   *As a student, I want to delete tasks so that I can remove cancelled or completed items.*  
   - **Acceptance:** Clicking Delete removes the task from SQLite and updates the list.

6. **Prevent Bad Submissions:**  
   *As a student, I want clear error messages when I leave a task title blank so that I do not accidentally save empty tasks.*  
   - **Acceptance:** Blank titles are rejected with a visible error banner and are not inserted into SQLite.
