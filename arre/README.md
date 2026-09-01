# ARRE — Aplicación web de joyería

Proyecto Flask para una landing page de joyería para dama y caballero.

## Estructura

```text
arre/
├── static/
│   ├── logo.svg
│   ├── style.css
│   └── script.js
├── templates/
│   └── index.html
├── README.md
└── arre.py
```

## Requisitos

Python 3.10 o superior y Flask.

Instalar Flask:

```bash
pip install flask
```

## Ejecutar

Desde la carpeta `arre`:

```bash
python arre.py
```

Después abre en el navegador:

```text
http://127.0.0.1:5000
```

## Funciones

- Landing page de ARRE.
- Tema de joyería para dama y caballero.
- Navbar responsive.
- Logo SVG.
- Cards con fotografías.
- Modal de registro.
- Modal de inicio de sesión.
- Validación de formularios con JavaScript.
- Bootstrap 5 por CDN.
- CSS y JavaScript separados en `static/`.

> El registro y login son una demostración frontend. No hay una base de datos ni autenticación real. Para producción se debe agregar backend, almacenamiento seguro de contraseñas y autenticación.
