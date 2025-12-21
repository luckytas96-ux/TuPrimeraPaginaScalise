# README pre-entrega 3 del curso de python

Proyecto Django correspondiente a la tercera entrega del curso de Python.

La página permite gestionar Clientes, Productos y Pedidos usando el patrón MVT de Django, con herencia de plantillas y un formulario de búsqueda en la base de datos.

Incluye además la pre-entrega 2 dentro del mismo repositorio.

---

# ORDEN PARA PROBAR LA WEB

A continuación se detalla paso a paso cómo probar la aplicación web y dónde se encuentra cada funcionalidad:

---

## 1 Iniciar el servidor

Ejecutar desde la carpeta raíz:

python manage.py runserver
Abrir en el navegador:
http://127.0.0.1:8000/

Verás la landing page construida con Bootstrap.

## 2 Crear un Cliente

Desde el menú superior, hacer clic en:

Clientes

Allí se carga un formulario para ingresar:

-nombre

-apellido

-email

-saldo

Presionar Guardar.
Esto agrega un cliente a la base de datos.

## 3 Crear un Producto

En el menú superior, hacer clic en:

Productos

Formulario para ingresar:

-nombre del producto

-precio

-Guardar.
Esto agrega un producto a la base de datos

## 4 Crear un Pedido
En el menú:

Pedidos

El formulario permite:

-seleccionar un cliente existente

-seleccionar un producto

-registrar automáticamente la fecha

-Guardar.

## 5 Buscar Clientes en la base de datos
En el menú:

Buscar

Ingresar parte del nombre de un cliente.
Presionar Buscar.

La página redirige a:

/resultados/

Mostrando la lista filtrada de clientes.


 ## UBICACIÓN DE FUNCIONALIDADES DENTRO DEL CÓDIGO

## Modelos
Ruta: clientesapp/models.py
Incluye:

-Cliente

-Producto

-Pedido

## Formularios
Ruta: clientesapp/forms.py
Incluye:

-ClienteForm

-ProductoForm

-PedidoForm

## Vistas
Ruta: clientesapp/views.py
Incluye:

-inicio → landing page

-crear_cliente

-crear_producto

-crear_pedido

-buscar_cliente

-resultados_busqueda

## Enrutamiento
App: clientesapp/urls.py

Proyecto: TuPrimeraPaginaScalise/urls.py

## Plantillas
clientesapp/templates/clientesapp/

Incluye:

-base.html → plantilla base con navbar y footer

-inicio.html → landing page

-Formularios:

clientes_form.html

productos_form.html

pedidos_form.html

-Búsqueda:

busqueda.html

resultados.html

## Archivos estáticos
static/css/style.css

## CÓMO EJECUTAR EL PROYECTO

## Instalar Django:

pip install django

## Aplicar migraciones:

python manage.py migrate

## Ejecutar servidor:

python manage.py runserver

## Abrir:
http://127.0.0.1:8000/

