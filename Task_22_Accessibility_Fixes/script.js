/**
 * Accessible Student Registration validation and keyboard-friendly feedback.
 */

function validateRegistrationForm(values) {
  const errors = {};
  const fullName = (values.fullName || "").trim();
  const studentEmail = (values.studentEmail || "").trim();
  const department = (values.department || "").trim();

  if (!fullName) {
    errors.fullName = "Please enter your full name.";
  }

  if (!studentEmail) {
    errors.studentEmail = "Please enter your student email address.";
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(studentEmail)) {
    errors.studentEmail = "Please enter a valid email address (e.g., student@example.edu).";
  }

  if (!department) {
    errors.department = "Please select your academic department.";
  }

  return errors;
}

function initRegistrationPage() {
  const form = document.getElementById("registrationForm");
  const fullNameInput = document.getElementById("fullName");
  const emailInput = document.getElementById("studentEmail");
  const departmentSelect = document.getElementById("department");
  const statusBanner = document.getElementById("statusBanner");
  const resetBtn = document.getElementById("resetBtn");

  const errorMap = {
    fullName: { input: fullNameInput, el: document.getElementById("fullNameError") },
    studentEmail: { input: emailInput, el: document.getElementById("studentEmailError") },
    department: { input: departmentSelect, el: document.getElementById("departmentError") },
  };

  function clearErrors() {
    Object.values(errorMap).forEach(({ input, el }) => {
      el.textContent = "";
      input.removeAttribute("aria-invalid");
    });
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    clearErrors();

    const errors = validateRegistrationForm({
      fullName: fullNameInput.value,
      studentEmail: emailInput.value,
      department: departmentSelect.value,
    });

    const errorKeys = Object.keys(errors);
    if (errorKeys.length > 0) {
      errorKeys.forEach((key) => {
        const target = errorMap[key];
        target.el.textContent = errors[key];
        target.input.setAttribute("aria-invalid", "true");
      });

      statusBanner.className = "status-banner status-error";
      statusBanner.textContent = `Please fix ${errorKeys.length} error(s) below before submitting.`;
      statusBanner.classList.remove("hidden");

      // Move keyboard focus directly to the first invalid control.
      errorMap[errorKeys[0]].input.focus();
      return;
    }

    const selectedMode =
      form.querySelector('input[name="studyMode"]:checked')?.value || "Full-Time";

    statusBanner.className = "status-banner status-success";
    statusBanner.textContent = `Registration submitted for ${fullNameInput.value.trim()} (${departmentSelect.value}, ${selectedMode}).`;
    statusBanner.classList.remove("hidden");
  });

  resetBtn.addEventListener("click", () => {
    clearErrors();
    statusBanner.classList.add("hidden");
    statusBanner.textContent = "";
  });
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", initRegistrationPage);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { validateRegistrationForm };
}
