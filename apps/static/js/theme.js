document.addEventListener("DOMContentLoaded", function () {
  const themeToggle = document.getElementById("themeToggle");
  const themeIcon = document.querySelector(".theme-toggle-icon");
  const html = document.documentElement;

  const currentTheme = localStorage.getItem("theme") || "light";
  html.setAttribute("data-theme", currentTheme);
  updateIcon(currentTheme);

  function updateIcon(theme) {
    if (theme === "dark") {
      themeIcon.textContent = "🌙";
    } else {
      themeIcon.textContent = "☀️";
    }
  }

  if (themeToggle) {
    themeToggle.addEventListener("click", () => {
      themeToggle.classList.add("rotating");
      const theme = html.getAttribute("data-theme") === "light" ? "dark" : "light";
      html.setAttribute("data-theme", theme);
      localStorage.setItem("theme", theme);

      setTimeout(() => {
        updateIcon(theme);
      }, 300);

      setTimeout(() => {
        themeToggle.classList.remove("rotating");
      }, 600);
    });
  }
});
