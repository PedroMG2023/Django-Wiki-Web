# Wiki - CS50W Project 1

Proyecto de Wiki desarrollado como parte del curso CS50W de Harvard. Permite crear, editar, buscar y visualizar páginas en formato Markdown, similar a una wiki colaborativa.

## Estructura del Proyecto

```
wiki/
├── encyclopedia/           # Aplicación principal de Django
│   ├── static/             # Archivos estáticos (CSS, imágenes)
│   ├── templates/          # Plantillas HTML
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── util.py
│   └── views.py
├── entries/                # Entradas de la wiki en formato Markdown (.md)
├── db.sqlite3              # Base de datos SQLite (generada automáticamente)
├── manage.py               # Script de gestión de Django
└── wiki/                   # Configuración global del proyecto
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Requisitos

- Python 3.8+
- Django 4.x
- markdown2

## Instalación (Linux/Ubuntu)

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/tu-repo.git
   cd tu-repo/wiki
   ```

2. **Crea y activa un entorno virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   # Si no tienes requirements.txt, instala manualmente:
   pip install django markdown2
   ```

4. **Realiza migraciones y ejecuta el servidor:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. **Accede a la aplicación:**
   Abre tu navegador en [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Instalación en Windows

1. **Clona el repositorio:**
   ```cmd
   git clone https://github.com/tu-usuario/tu-repo.git
   cd tu-repo\wiki
   ```

2. **Crea y activa un entorno virtual:**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Instala las dependencias:**
   ```cmd
   pip install -r requirements.txt
   REM Si no tienes requirements.txt, instala manualmente:
   pip install django markdown2
   ```

4. **Realiza migraciones y ejecuta el servidor:**
   ```cmd
   python manage.py migrate
   python manage.py runserver
   ```

5. **Accede a la aplicación:**
   Abre tu navegador en [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Uso

- Crea, edita y busca páginas usando la barra lateral.
- Las páginas se almacenan en `entries/` como archivos Markdown.
- El diseño es responsivo y amigable, incluye un toque divertido con el pato de CS50.

## Notas

- No subas `db.sqlite3` ni archivos sensibles al repositorio.
- Personaliza este README agregando capturas de pantalla, instrucciones adicionales o créditos.

---
Proyecto realizado para CS50W Web Programming with Python and JavaScript.
