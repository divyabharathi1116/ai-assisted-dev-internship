# Data Model – College Placement Portal

1. **`students`**: `id`, `roll_no` (unique), `student_name`, `department`, `cgpa`, `active_backlogs`, `skills`, `resume_link`, `verification_status` (`PENDING`/`VERIFIED`/`REJECTED`), `verified_by`, `updated_at`.
2. **`drives`**: `id`, `company_name`, `role_title`, `min_cgpa`, `max_backlogs`, `allowed_departments`, `drive_date`, `created_at`.
3. **`drive_attendance`**: `id`, `drive_id` (FK), `student_id` (FK), `attendance_status` (`REGISTERED`/`ATTENDED`/`ABSENT`), `updated_at`, `UNIQUE(drive_id, student_id)`.
