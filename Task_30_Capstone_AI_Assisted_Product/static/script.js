document.addEventListener("DOMContentLoaded", function () {
  // Interactive resource category filter on /resources
  var filterSelect = document.getElementById("resource-filter");
  if (filterSelect) {
    filterSelect.addEventListener("change", function () {
      var selected = filterSelect.value;
      var cards = document.querySelectorAll(".resource-card");
      cards.forEach(function (card) {
        var category = card.getAttribute("data-category");
        if (selected === "All" || category === selected) {
          card.style.display = "block";
        } else {
          card.style.display = "none";
        }
      });
    });
  }

  // Interactive skill checklist counter on /roadmap/<id>
  var checkboxes = document.querySelectorAll(".skill-checkbox");
  var progressText = document.getElementById("skill-progress");
  if (checkboxes.length > 0 && progressText) {
    function updateProgress() {
      var checked = 0;
      checkboxes.forEach(function (box) {
        if (box.checked) {
          checked += 1;
        }
      });
      progressText.textContent = checked + " of " + checkboxes.length + " skills checked";
    }
    checkboxes.forEach(function (box) {
      box.addEventListener("change", updateProgress);
    });
  }
});
