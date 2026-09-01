document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.querySelector(".lua-navbar");

  // Efecto de navegación al hacer scroll.
  const updateNavbar = () => {
    navbar?.classList.toggle("scrolled", window.scrollY > 30);
  };

  updateNavbar();
  window.addEventListener("scroll", updateNavbar);

  // Cierra el menú móvil después de seleccionar un enlace.
  document.querySelectorAll(".navbar .nav-link").forEach((link) => {
    link.addEventListener("click", () => {
      const menu = document.querySelector("#navbarLUA");
      if (menu?.classList.contains("show")) {
        bootstrap.Collapse.getOrCreateInstance(menu).hide();
      }
    });
  });

  // Mostrar / ocultar contraseña.
  document.querySelectorAll(".password-toggle").forEach((button) => {
    button.addEventListener("click", () => {
      const input = document.getElementById(button.dataset.target);
      const icon = button.querySelector("i");

      if (!input) return;

      const isPassword = input.type === "password";
      input.type = isPassword ? "text" : "password";
      icon.classList.toggle("bi-eye", !isPassword);
      icon.classList.toggle("bi-eye-slash", isPassword);
      button.setAttribute("aria-label", isPassword ? "Ocultar contraseña" : "Mostrar contraseña");
    });
  });

  // Helper para mostrar mensajes de formularios.
  const showMessage = (element, text, type = "success") => {
    if (!element) return;
    element.textContent = text;
    element.className = `form-message mt-3 mb-0 text-${type}`;
  };

  // Inicio de sesión: demo frontend.
  const loginForm = document.getElementById("loginForm");
  const loginMessage = document.getElementById("loginMessage");

  loginForm?.addEventListener("submit", (event) => {
    event.preventDefault();

    if (!loginForm.checkValidity()) {
      event.stopPropagation();
      loginForm.classList.add("was-validated");
      showMessage(loginMessage, "Revisa los campos marcados.", "danger");
      return;
    }

    const email = document.getElementById("loginEmail").value.trim();

    showMessage(
      loginMessage,
      `¡Bienvenido a LUA! Se validó el formulario para ${email}.`,
      "success"
    );

    // Nota: esta demo no conecta con una base de datos ni autentica usuarios reales.
    setTimeout(() => {
      loginForm.reset();
      loginForm.classList.remove("was-validated");
      bootstrap.Modal.getOrCreateInstance(document.getElementById("loginModal")).hide();
    }, 1600);
  });

  // Registro: demo frontend.
  const registerForm = document.getElementById("registerForm");
  const registerMessage = document.getElementById("registerMessage");

  registerForm?.addEventListener("submit", (event) => {
    event.preventDefault();

    const password = document.getElementById("registerPassword");
    const confirm = document.getElementById("registerConfirm");

    confirm.setCustomValidity(
      password.value !== confirm.value ? "Las contraseñas no coinciden." : ""
    );

    if (!registerForm.checkValidity()) {
      event.stopPropagation();
      registerForm.classList.add("was-validated");
      showMessage(registerMessage, "Revisa los campos marcados.", "danger");
      return;
    }

    const name = document.getElementById("registerName").value.trim();

    showMessage(
      registerMessage,
      `¡Cuenta creada, ${name}! Bienvenido/a a LUA.`,
      "success"
    );

    // Nota: esta demo solo valida datos en el navegador.
    setTimeout(() => {
      registerForm.reset();
      registerForm.classList.remove("was-validated");
      confirm.setCustomValidity("");
      bootstrap.Modal.getOrCreateInstance(document.getElementById("registerModal")).hide();
    }, 1800);
  });

  // Restablece mensajes al cerrar los modales.
  ["loginModal", "registerModal"].forEach((modalId) => {
    const modal = document.getElementById(modalId);

    modal?.addEventListener("hidden.bs.modal", () => {
      const form = modal.querySelector("form");
      const message = modal.querySelector(".form-message");

      form?.classList.remove("was-validated");
      if (message) {
        message.textContent = "";
        message.className = "form-message mt-3 mb-0";
      }
    });
  });
});
