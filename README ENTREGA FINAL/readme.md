# README proyecto final del curso de python
  
Aplicación web estilo blog desarrollada con Django, que incluye autenticación, perfiles, páginas, mensajería y panel de administración.

Incluye además las pre-entregas anteriores dentro del mismo repositorio.

---

## DESCRIPCIÓN GENERAL

La aplicación permite:

- Navegar una página principal
- Acceder a una sección “Acerca de mí”
- Visualizar un listado de páginas
- Crear, editar y eliminar páginas (solo usuarios logueados)
- Registro, login y logout de usuarios
- Perfil de usuario editable con avatar y biografía
- Cambio de contraseña
- Mensajería interna entre usuarios
- Panel de administración Django

El diseño utiliza Bootstrap y herencia de templates.

---

## ESTRUCTURA DEL PROYECTO

- **core**: vistas principales (Home, About)
- **pages**: modelo principal del blog (CRUD de páginas)
- **accounts**: registro, login, logout, perfil y cambio de contraseña
- **messenger**: sistema de mensajes entre usuarios
- **templates**: templates HTML con herencia (`base.html`)
- **static**: archivos estáticos (CSS)
- **admin**: gestión de modelos desde Django Admin

---

## 🚀 Cómo ejecutar el proyecto

1. Clonar el repositorio:

git clone https://github.com/TU_USUARIO/TuPrimeraPaginaScalise.git
Crear y activar entorno virtual:

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

2. Instalar dependencias:

pip install -r requirements.txt

3. Ejecutar migraciones:

python manage.py makemigrations
python manage.py migrate

4. Crear superusuario:

python manage.py createsuperuser

5. Levantar el servidor:

python manage.py runserver

6. Abrir en el navegador:

http://127.0.0.1:8000/


## ORDEN RECOMENDADO PARA PROBAR LA APLICACIÓN

1. Home

Ruta: /

Página principal con navegación

2. About

Ruta: /about/

Información del autor del sitio

3. Registro

Ruta: /accounts/signup/

Crear un nuevo usuario

4. Login

Ruta: /accounts/login/

5. Perfil

Ruta: /accounts/profile/

Ver y editar datos del usuario

Cambiar contraseña

6. Pages (Blog)

Ruta: /pages/

Listado de páginas

Si no hay páginas, muestra mensaje “No hay páginas aún”

“Leer más” navega al detalle

7. Crear / Editar / Borrar Page

Solo disponible para usuarios logueados

8. Mensajes

Ruta: /messages/

Inbox de mensajes

Envío de mensajes entre usuarios

9. Logout

Cierre de sesión y redirección al Home

10. Admin

Ruta: /admin/

Gestión de usuarios, páginas, perfiles y mensajes