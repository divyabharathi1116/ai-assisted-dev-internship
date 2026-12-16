document.addEventListener("DOMContentLoaded", () => {
  const weatherForm = document.getElementById("weatherForm");
  const cityInput = document.getElementById("cityInput");
  const submitBtn = document.getElementById("submitBtn");
  const loadingIndicator = document.getElementById("loadingIndicator");
  const errorBox = document.getElementById("errorBox");
  const weatherCard = document.getElementById("weatherCard");

  const locationTitle = document.getElementById("locationTitle");
  const weatherDescription = document.getElementById("weatherDescription");
  const tempValue = document.getElementById("tempValue");
  const humidityValue = document.getElementById("humidityValue");
  const windValue = document.getElementById("windValue");

  function setLoading(isLoading) {
    submitBtn.disabled = isLoading;
    if (isLoading) {
      loadingIndicator.classList.remove("hidden");
    } else {
      loadingIndicator.classList.add("hidden");
    }
  }

  function showError(message) {
    weatherCard.classList.add("hidden");
    errorBox.textContent = message;
    errorBox.classList.remove("hidden");
  }

  function showWeather(data) {
    errorBox.classList.add("hidden");
    const place = data.country ? `${data.city}, ${data.country}` : data.city;
    locationTitle.textContent = place;
    weatherDescription.textContent = data.description;
    tempValue.textContent = `${data.temperature} ${data.temperature_unit}`;
    humidityValue.textContent = `${data.humidity}${data.humidity_unit}`;
    windValue.textContent = `${data.wind_speed} ${data.wind_speed_unit}`;
    weatherCard.classList.remove("hidden");
  }

  weatherForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const city = cityInput.value.trim();

    if (!city) {
      showError("Please enter a city name.");
      return;
    }

    errorBox.classList.add("hidden");
    weatherCard.classList.add("hidden");
    setLoading(true);

    try {
      const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
      const payload = await response.json();

      if (!response.ok) {
        showError(payload.error || "Unable to fetch weather right now.");
        return;
      }

      showWeather(payload);
    } catch {
      showError("Network error while contacting the dashboard server.");
    } finally {
      setLoading(false);
    }
  });
});
