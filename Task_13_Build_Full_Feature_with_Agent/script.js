/**
 * Student Resource Finder - Search and Filter Logic
 * Supports searching by title/description/keywords and filtering by category and difficulty.
 */

function filterResources(resources, searchQuery, selectedCategory, selectedDifficulty) {
  const normalizedQuery = (searchQuery || "").trim().toLowerCase();
  const category = selectedCategory || "all";
  const difficulty = selectedDifficulty || "all";

  return resources.filter((resource) => {
    const title = (resource.title || "").toLowerCase();
    const description = (resource.description || "").toLowerCase();
    const keywords = Array.isArray(resource.keywords) ? resource.keywords : [];

    const matchesQuery =
      normalizedQuery === "" ||
      title.includes(normalizedQuery) ||
      description.includes(normalizedQuery) ||
      keywords.some((kw) => String(kw).toLowerCase().includes(normalizedQuery));

    const matchesCategory = category === "all" || resource.category === category;
    const matchesDifficulty = difficulty === "all" || resource.difficulty === difficulty;

    return matchesQuery && matchesCategory && matchesDifficulty;
  });
}

function getDifficultyBadgeClass(difficulty) {
  const level = (difficulty || "").toLowerCase();
  if (level === "beginner") return "badge-beginner";
  if (level === "intermediate") return "badge-intermediate";
  return "badge-advanced";
}

function initApp() {
  const searchInput = document.getElementById("searchInput");
  const categoryFilter = document.getElementById("categoryFilter");
  const difficultyFilter = document.getElementById("difficultyFilter");
  const clearFiltersBtn = document.getElementById("clearFiltersBtn");
  const resourceGrid = document.getElementById("resourceGrid");
  const resultsCount = document.getElementById("resultsCount");
  const emptyState = document.getElementById("emptyState");

  let allResources = [];

  function populateCategories(resources) {
    const categories = Array.from(new Set(resources.map((item) => item.category))).sort();
    categories.forEach((cat) => {
      const option = document.createElement("option");
      option.value = cat;
      option.textContent = cat;
      categoryFilter.appendChild(option);
    });
  }

  function renderResources(filtered) {
    resourceGrid.innerHTML = "";

    if (filtered.length === 0) {
      resourceGrid.classList.add("hidden");
      emptyState.classList.remove("hidden");
      resultsCount.textContent = `Showing 0 of ${allResources.length} resources`;
      return;
    }

    emptyState.classList.add("hidden");
    resourceGrid.classList.remove("hidden");
    resultsCount.textContent = `Showing ${filtered.length} of ${allResources.length} resources`;

    filtered.forEach((resource) => {
      const card = document.createElement("article");
      card.className = "resource-card";

      const meta = document.createElement("div");
      meta.className = "card-meta";

      const catBadge = document.createElement("span");
      catBadge.className = "badge badge-category";
      catBadge.textContent = resource.category;

      const diffBadge = document.createElement("span");
      diffBadge.className = `badge ${getDifficultyBadgeClass(resource.difficulty)}`;
      diffBadge.textContent = resource.difficulty;

      meta.appendChild(catBadge);
      meta.appendChild(diffBadge);

      const title = document.createElement("h2");
      title.textContent = resource.title;

      const desc = document.createElement("p");
      desc.textContent = resource.description;

      const kwContainer = document.createElement("div");
      kwContainer.className = "keyword-list";
      (resource.keywords || []).forEach((kw) => {
        const tag = document.createElement("span");
        tag.className = "keyword-tag";
        tag.textContent = `#${kw}`;
        kwContainer.appendChild(tag);
      });

      card.appendChild(meta);
      card.appendChild(title);
      card.appendChild(desc);
      card.appendChild(kwContainer);
      resourceGrid.appendChild(card);
    });
  }

  function applyFilters() {
    const filtered = filterResources(
      allResources,
      searchInput.value,
      categoryFilter.value,
      difficultyFilter.value
    );
    renderResources(filtered);
  }

  function clearFilters() {
    searchInput.value = "";
    categoryFilter.value = "all";
    difficultyFilter.value = "all";
    applyFilters();
  }

  searchInput.addEventListener("input", applyFilters);
  categoryFilter.addEventListener("change", applyFilters);
  difficultyFilter.addEventListener("change", applyFilters);
  clearFiltersBtn.addEventListener("click", clearFilters);

  fetch("data/resources.json")
    .then((response) => {
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      return response.json();
    })
    .then((data) => {
      allResources = data;
      populateCategories(allResources);
      applyFilters();
    })
    .catch(() => {
      resultsCount.textContent =
        "Unable to load data/resources.json. Start a local server (e.g., py -m http.server 8000) and open http://localhost:8000.";
      emptyState.classList.remove("hidden");
    });
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", initApp);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { filterResources, getDifficultyBadgeClass };
}
