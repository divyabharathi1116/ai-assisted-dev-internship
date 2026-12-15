# Feature Specification – Student Resource Finder

## 1. Purpose
Help students quickly discover relevant fictional study guides and practice exercises using instant text search and dropdown filters.

## 2. Expected Feature Behaviour

### A. Initial Load
- Load resources from `data/resources.json`.
- Display all 10 resources as cards showing **Title**, **Category**, **Difficulty**, **Description**, and **Keywords**.
- Populate category and difficulty filter options (`All Categories`, `All Levels`, plus each distinct value).
- Display a live count (e.g., `Showing 10 of 10 resources`).

### B. Search Input (Title & Keywords)
- Typing in the search box filters cards immediately (`input` event).
- Search is case-insensitive and ignores leading/trailing spaces.
- Matches against `title`, `description`, or any entry in `keywords`.
- An empty search box matches all resources (subject to active dropdown filters).

### C. Category & Difficulty Filters
- Selecting a category shows only resources matching that exact `category`.
- Selecting a difficulty level shows only resources matching that exact `difficulty` (`Beginner`, `Intermediate`, `Advanced`).
- Search text, category filter, and difficulty filter combine using **AND** logic.

### D. Clear Filters Button
- Clicking **Clear Filters** resets the search box to `""`, sets Category to `"all"`, sets Difficulty to `"all"`, and renders all resources again.

### E. Empty Search Results & Responsive UI
- When zero resources match the active filters, hide the empty grid and display a friendly message: `"No matching resources found. Try a different keyword or clear your filters."`
- Grid adjusts smoothly from 3 columns on wide screens to 2 columns on tablets and 1 column on mobile screens.
