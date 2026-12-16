document.addEventListener("DOMContentLoaded", () => {
  const deleteForms = document.querySelectorAll(".js-delete-form");
  deleteForms.forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!window.confirm("Delete this study task?")) {
        event.preventDefault();
      }
    });
  });
});
