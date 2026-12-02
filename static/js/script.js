document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.querySelector(".lua-navbar");
  const leftMenu = document.getElementById("leftMenu");

  const updateNavbar = () => {
    navbar?.classList.toggle("scrolled", window.scrollY > 30);
  };

  updateNavbar();
  window.addEventListener("scroll", updateNavbar);

  document.querySelectorAll(".navbar .nav-link").forEach((link) => {
    link.addEventListener("click", () => {
      const menu = document.querySelector("#navbarARRE");
      if (menu?.classList.contains("show")) {
        bootstrap.Collapse.getOrCreateInstance(menu).hide();
      }
    });
  });

  leftMenu?.addEventListener("shown.bs.offcanvas", () => {
    leftMenu.classList.add("showing-links");
  });

  leftMenu?.addEventListener("hidden.bs.offcanvas", () => {
    leftMenu.classList.remove("showing-links");
  });

  document.querySelectorAll(".password-toggle").forEach((button) => {
    button.addEventListener("click", () => {
      const input = document.getElementById(button.dataset.target);
      const icon = button.querySelector("i");

      if (!input) return;

      const isPassword = input.type === "password";
      input.type = isPassword ? "text" : "password";
      icon.classList.toggle("fa-eye", !isPassword);
      icon.classList.toggle("fa-eye-slash", isPassword);
      button.classList.toggle("is-visible", isPassword);
      button.setAttribute("aria-label", isPassword ? "Ocultar contraseña" : "Mostrar contraseña");
    });
  });
});