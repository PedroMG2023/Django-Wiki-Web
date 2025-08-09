<img src="https://sp-ao.shortpixel.ai/client/to_webp,q_glossy,ret_img,w_971,h_512/https://web50xni.code-fu.net.ni/wp-content/uploads/2024/05/web50.png" alt="Description" width="500" height="300">
<img src= "https://blueshelltech.com/media/2021/05/python-django-1024x576.jpg" alt="Description" width="500" height="300">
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

- Python 3.8+ [Instalacion en Windows](https://www.python.org/downloads/windows/) / Ubuntu ya lo trae por defecto
- git [Instalacion en Windows](https://git-scm.com/) / Ubuntu ya lo trae por defecto
- Django 4.x (Instalacion en los siguientes comandos)
- markdown2 (Instalacion en los siguientes comandos)

## Instalación en Windows
0. Se recomienda hacer los siguientes comando usando el **cmd**, ya que el terminal predeterminado de windows almenos en mi caso ejecutaba powershell y tiene ciertas restricciones
   con ejecutar scripts como el venv/bin/activate
   
2. **Clona el repositorio:**
   ```cmd
   git clone https://github.com/PedroMG2023/cs50w-project1.git
   cd cs50w-project1
   ```

3. **Crea y activa un entorno virtual:**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

4. **Instala las dependencias:**
   ```cmd
   pip install -r requirements.txt
   REM Si no tienes requirements.txt, instala manualmente:
   pip install django markdown2
   ```

5. **Realiza migraciones y ejecuta el servidor:**
   ```cmd
   python manage.py migrate
   python manage.py runserver
   ```

6. **Accede a la aplicación:**
   Abre tu navegador en [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Instalación (Linux/Ubuntu)
Ya que este proyecto fue realizado en este sistema operativo🐧 los siguientes pasos difieren un poco de windows 

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/PedroMG2023/cs50w-project1.git
   cd cs50w-project1/wiki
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

## Uso

- Crea, edita y busca páginas usando la barra lateral.
- Las páginas se almacenan en `entries/` como archivos Markdown.
- El diseño es responsivo y amigable, incluye un toque divertido con el pato de CS50.


---
Proyecto realizado para Web50.ni Programacion con Python y JavaScript.
