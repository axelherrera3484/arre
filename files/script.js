document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.querySelector(".lua-navbar");
  const leftMenu = document.getElementById("leftMenu");

  // Efecto de navegación al hacer scroll.
  const updateNavbar = () => {
    navbar?.classList.toggle("scrolled", window.scrollY > 30);
  };

  updateNavbar();
  window.addEventListener("scroll", updateNavbar);

  // Cierra el menú principal (móvil) después de seleccionar un enlace.
  document.querySelectorAll(".navbar .nav-link").forEach((link) => {
    link.addEventListener("click", () => {
      const menu = document.querySelector("#navbarARRE");
      if (menu?.classList.contains("show")) {
        bootstrap.Collapse.getOrCreateInstance(menu).hide();
      }
    });
  });

  // Aparición escalonada de los enlaces del menú lateral al abrirse.
  leftMenu?.addEventListener("shown.bs.offcanvas", () => {
    leftMenu.classList.add("showing-links");
  });

  leftMenu?.addEventListener("hidden.bs.offcanvas", () => {
    leftMenu.classList.remove("showing-links");
  });

  // Mostrar / ocultar contraseña (solo apoyo visual, sin validar nada).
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
