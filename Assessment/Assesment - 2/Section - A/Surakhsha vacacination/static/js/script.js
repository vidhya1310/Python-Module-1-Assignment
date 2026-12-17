document.addEventListener("DOMContentLoaded", function () {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".nav-links");

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      const isOpen = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(isOpen));
      toggle.textContent = isOpen ? "×" : "☰";
    });
  }

  // Prevent accidental empty submissions and give a small visual response.
  document.querySelectorAll("form").forEach(function (form) {
    form.addEventListener("submit", function () {
      const submitButton = form.querySelector('button[type="submit"], button:not([type])');
      if (submitButton && form.checkValidity()) {
        submitButton.disabled = true;
        submitButton.textContent = "Please wait...";
      }
    });
  });

  // Hide Django-style alerts when the close button is clicked.
  document.querySelectorAll("[data-dismiss]").forEach(function (button) {
    button.addEventListener("click", function () {
      const alert = button.closest(".alert-error, .alert-success, .error");
      if (alert) alert.remove();
    });
  });
});
