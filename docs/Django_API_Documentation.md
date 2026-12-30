
# Desarrollo de una API REST para la gestión de usuarios y streamers favoritos de Twitch con Django

**Autora:** Alba Bigarella Martínez  
**Curso académico:** 2026-2027  
**Formación:** Máster en Desarrollo de Aplicaciones Web

---

## Índice

1. [Introducción](#1-introducción)
2. [Objetivos](#2-objetivos)
3. [Análisis del proyecto](#3-análisis-del-proyecto)
    3.1. [Estructura del proyecto](#31-estructura-del-proyecto)
    3.2. [Flujo del proyecto](#32-flujo-del-proyecto)
4. [Desarrollo del proyecto](#4-desarrollo-del-proyecto)
    4.1. [Preparación del entorno de trabajo](#41-preparación-del-entorno-de-trabajo)
    4.2. [Base de datos con MySQL](#42-base-de-datos-con-mysql)
    4.3. [Desarrollo de la API](#43-desarrollo-de-la-api)
5. [Pruebas](#5-pruebas)
    5.1. [Gestión de usuarios](#51-gestión-de-usuarios)
    5.2. [Gestión de streamers favoritos](#52-gestión-de-streamers-favoritos)
    5.3. [Consulta de información de streamers](#53-consulta-de-información-de-streamers)
    5.4. [Pruebas automatizadas con pytest](#54-pruebas-automatizadas-con-pytest)
6. [Observaciones](#6-observaciones)
7. [Conclusiones](#7-conclusiones)
8. [Bibliografía y recursos utilizados](#8-bibliografía-y-recursos-utilizados)

---

# 1. Introducción

El objetivo de este proyecto es desarrollar una API REST utilizando Python y Django REST Framework que permita gestionar usuarios y sus streamers favoritos de la plataforma Twitch.

La aplicación permite realizar operaciones CRUD (*Create, Read, Update, Delete*) sobre los usuarios registrados, así como gestionar sus preferencias de streamers. Además, se conecta con la API oficial de Twitch para obtener información actualizada sobre los canales, incluyendo sus datos públicos y su estado de actividad.

Para almacenar la información se ha utilizado una base de datos relacional MySQL. De esta manera, los datos de los usuarios y sus streamers favoritos permanecen almacenados y pueden consultarse o modificarse mediante los diferentes endpoints de la API.

A diferencia de la implementación anterior desarrollada con FastAPI, en esta ocasión se ha utilizado Django como framework principal y Django REST Framework para construir la API. Se han utilizado modelos de Django para representar las entidades de la base de datos, serializers para validar y transformar los datos y ViewSets y vistas basadas en clases para gestionar las peticiones HTTP.

El proyecto se ha organizado en diferentes aplicaciones, separando la gestión de usuarios, los streamers favoritos, la comunicación con Twitch y la configuración general. Esta organización permite mantener el código estructurado y facilita su mantenimiento y ampliación.

Por último, se han preparado pruebas automatizadas con pytest y una colección de peticiones en Bruno para comprobar el funcionamiento de los diferentes endpoints y las respuestas de la API ante distintas situaciones.

# 2. Objetivos

El objetivo principal es desarrollar una API REST funcional utilizando Django REST Framework que permita gestionar usuarios y sus streamers favoritos, integrando una base de datos MySQL y la API externa de Twitch.

Para conseguirlo, se han establecido los siguientes objetivos específicos:

- Crear una API REST utilizando Django y Django REST Framework
- Implementar las operaciones CRUD para la gestión de usuarios
- Diseñar modelos de datos para almacenar usuarios y sus streamers favoritos
- Establecer una relación entre usuarios y streamers favoritos
- Permitir que cada usuario pueda añadir, consultar y eliminar sus streamers favoritos
- Integrar la API oficial de Twitch para consultar información de los streamers
- Comprobar si los streamers favoritos se encuentran en directo
- Utilizar serializers para validar los datos recibidos y estructurar las respuestas
- Gestionar adecuadamente los errores mediante códigos de estado HTTP
- Generar documentación interactiva de la API mediante Swagger
- Realizar pruebas automatizadas con pytest para verificar el funcionamiento de la aplicación
- Documentar el desarrollo y los resultados obtenidos

# 3. Análisis del proyecto

Antes de comenzar con la implementación, se ha definido una estructura modular para organizar los diferentes componentes de la aplicación y evitar concentrar toda la lógica en un único archivo.

El proyecto combina tres elementos principales:

- **Django REST Framework:** se encarga de recibir las peticiones HTTP, procesarlas y devolver las respuestas correspondientes en formato JSON.
- **MySQL:** almacena la información persistente de los usuarios y sus streamers favoritos.
- **Twitch API:** proporciona información externa sobre los streamers registrados como favoritos o consultados mediante la aplicación.

## Repositorio de GitHub

El código fuente del proyecto se encuentra disponible en el siguiente repositorio de GitHub:

**[Twitch API with Django – GitHub Repository](<https://github.com/abigarella-dev/master-02-assignment-django.git>)**

## 3.1. Estructura del proyecto

El proyecto se ha organizado en diferentes aplicaciones y archivos, separando las responsabilidades de cada parte de la API.

La estructura general es la siguiente:

```text
master-02-assignment-django/
│
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── exceptions.py
│   └── views.py
│
├── users/
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── favorites/
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── twitch/
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── bruno-django/
├── docs/
├── sql-scripts/
├── conftest.py
├── manage.py
├── pytest.ini
├── .env
├── .env.template
├── .gitignore
├── requirements.txt
└── README.md
```

La organización de los archivos responde a las siguientes responsabilidades:

| Archivo / Carpeta | Descripción |
|---|---|
| `manage.py` | Archivo que permite ejecutar los comandos de administración de Django. |
| `config/settings.py` | Contiene la configuración general del proyecto, las aplicaciones instaladas, la conexión con MySQL y las variables de Twitch. |
| `config/urls.py` | Define las rutas principales de la aplicación y registra las URLs de las diferentes aplicaciones. |
| `core/` | Contiene funcionalidades comunes del proyecto, como la vista inicial y la gestión personalizada de excepciones. |
| `users/models.py` | Define el modelo de usuario y sus campos en la base de datos. |
| `users/serializers.py` | Valida y transforma los datos de los usuarios para las peticiones y respuestas de la API. |
| `users/views.py` | Implementa las operaciones CRUD de los usuarios mediante un ModelViewSet. |
| `users/urls.py` | Registra las rutas correspondientes a la gestión de usuarios mediante un router de Django REST Framework. |
| `favorites/models.py` | Define el modelo de los streamers favoritos y su relación con los usuarios. |
| `favorites/serializers.py` | Valida y transforma los datos de los streamers favoritos. |
| `favorites/views.py` | Gestiona la creación, consulta y eliminación de los streamers favoritos. |
| `favorites/urls.py` | Define las rutas para gestionar los favoritos de cada usuario. |
| `twitch/services.py` | Gestiona la autenticación y las peticiones a la API oficial de Twitch. |
| `twitch/views.py` | Contiene los endpoints para consultar información de streamers y el estado de los favoritos. |
| `twitch/serializers.py` | Define la estructura de los datos devueltos por las consultas a Twitch. |
| `twitch/urls.py` | Registra los endpoints relacionados con Twitch. |
| `*/tests.py` | Contiene las pruebas automatizadas de las diferentes aplicaciones. |
| `conftest.py` | Define fixtures compartidas para las pruebas, como el cliente de la API y un usuario de prueba. |
| `pytest.ini` | Configura pytest para utilizar los ajustes del proyecto Django. |
| `bruno-django/` | Contiene las peticiones utilizadas para probar los diferentes endpoints mediante Bruno. |
| `sql-scripts/` | Almacena los scripts SQL necesarios para crear y configurar la base de datos. |
| `.env` | Contiene las variables de entorno privadas, como las credenciales de MySQL y Twitch. |
| `.env.template` | Muestra las variables de entorno necesarias para configurar el proyecto sin incluir credenciales reales. |
| `.gitignore` | Define los archivos y carpetas que Git debe ignorar. |
| `requirements.txt` | Contiene las dependencias de Python necesarias para ejecutar el proyecto. |

## 3.2. Flujo del proyecto

El funcionamiento general de la aplicación comienza cuando un cliente realiza una petición HTTP a uno de los endpoints disponibles. Django recibe la petición y la dirige a la vista correspondiente mediante la configuración de URLs.

En función del recurso solicitado, la vista utiliza los modelos y serializers necesarios para acceder a la base de datos, validar los datos y construir la respuesta.

El flujo general es el siguiente:

```text
Cliente HTTP (Bruno)
        |
        v
config/urls.py
        |
        ├── users/urls.py
        │       |
        │       v
        │   users/views.py
        │       |
        │       v
        │   users/serializers.py
        │       |
        │       v
        │   users/models.py
        │       |
        │       v
        │      MySQL
        │
        ├── favorites/urls.py
        │       |
        │       v
        │   favorites/views.py
        │       |
        │       ├── favorites/serializers.py
        │       ├── favorites/models.py
        │       ├── users/models.py
        │       └── twitch/services.py
        │
        └── twitch/urls.py
                |
                v
            twitch/views.py
                |
                ├── twitch/serializers.py
                ├── users/models.py
                └── twitch/services.py
                        |
                        v
                    Twitch API
```

Como se puede observar, cada aplicación utiliza los módulos que necesita para realizar sus operaciones.

La aplicación `users` se encarga de gestionar los usuarios y acceder a sus registros en MySQL. La aplicación `favorites` utiliza el modelo de usuarios para asociar cada streamer favorito con su propietario y consulta el servicio de Twitch antes de guardar un nuevo favorito.

Por otro lado, la aplicación `twitch` utiliza el módulo `services.py` para comunicarse con la API externa y obtener información actualizada de los streamers.

De esta manera, se separa la lógica de acceso a los datos de la comunicación con servicios externos y de la gestión de las peticiones HTTP.

# 4. Desarrollo del proyecto

## 4.1. Preparación del entorno de trabajo

### Creación del entorno virtual

Para desarrollar el proyecto se ha utilizado Python y un entorno virtual independiente, evitando mezclar las dependencias de esta aplicación con las de otros proyectos.

El entorno virtual se ha creado utilizando el siguiente comando:

```bash
python -m venv .venv
```

Posteriormente, se ha activado mediante:

```bash
source .venv/bin/activate
```

Una vez activado el entorno, se han instalado las dependencias necesarias para trabajar con Django, Django REST Framework, MySQL, Twitch y las pruebas automatizadas.

Las dependencias utilizadas se han recogido en el archivo `requirements.txt`, permitiendo reproducir el entorno de desarrollo mediante:

```bash
pip install -r requirements.txt
```

### Organización del proyecto con Git

Para llevar a cabo el control de versiones del proyecto se ha utilizado Git y GitHub. Esto permite mantener un historial de los cambios realizados y disponer de una copia remota del código fuente.

### Tecnologías y herramientas seleccionadas

**Django**

Se ha utilizado Django como framework principal para desarrollar la aplicación backend. Proporciona una estructura organizada para gestionar la configuración, las aplicaciones, los modelos y las rutas del proyecto.

**Django REST Framework**

Se ha utilizado Django REST Framework para construir la API REST. Esta extensión permite gestionar las peticiones HTTP, utilizar serializers para validar los datos y desarrollar vistas mediante clases como `APIView`, `GenericViewSet` y `ModelViewSet`.

**MySQL**

Se ha utilizado MySQL como sistema de gestión de bases de datos para almacenar la información de los usuarios y sus streamers favoritos. La conexión con la base de datos se realiza mediante el motor de Django y el paquete `mysqlclient`.

**Bruno**

Se ha utilizado Bruno para realizar pruebas manuales de los endpoints. Permite configurar solicitudes GET, POST, PATCH y DELETE, enviar datos en formato JSON y comprobar las respuestas obtenidas.

**pytest**

Se ha utilizado pytest junto con pytest-django para desarrollar y ejecutar pruebas automatizadas que permiten comprobar el funcionamiento de las diferentes operaciones de la API.

### Configuración de las variables de entorno

Para evitar incluir credenciales directamente en el código, se ha utilizado un archivo `.env` donde se almacenan los datos de conexión con MySQL y las credenciales necesarias para acceder a Twitch. Por motivos de seguridad, el archivo `.env` se ha añadido a `.gitignore` para evitar que se publique en el repositorio. Además, se ha creado el archivo `.env.template` para indicar qué variables deben configurarse al ejecutar el proyecto, sin incluir las credenciales reales.

Las variables de entorno se cargan desde `config/settings.py` mediante la biblioteca `python-dotenv`.

Las variables utilizadas son:

- `SECRET_KEY`: clave secreta de Django.
- `DEBUG`: activa o desactiva el modo de depuración.
- `DB_HOST`: dirección del servidor MySQL.
- `DB_PORT`: puerto de conexión con MySQL.
- `DB_USER`: usuario de la base de datos.
- `DB_PASSWORD`: contraseña del usuario de MySQL.
- `DB_NAME`: nombre de la base de datos.
- `TWITCH_CLIENT_ID`: identificador de la aplicación registrada en Twitch.
- `TWITCH_CLIENT_SECRET`: clave secreta de la aplicación de Twitch.

## 4.2. Base de datos con MySQL

Para almacenar la información de la aplicación se ha utilizado una base de datos MySQL denominada `twitch_api_django`.

La conexión se configura en el archivo `config/settings.py`, utilizando el motor `django.db.backends.mysql`.

El diseño contempla dos modelos principales:

- `User`: almacena los usuarios registrados en la aplicación.
- `FavoriteStreamer`: almacena los streamers favoritos asociados a cada usuario.

### Creación de la base de datos

En primer lugar, se ha creado la base de datos mediante un script SQL independiente ubicado en `sql-scripts/01-create-database.sql`.

El script utilizado es el siguiente:

```sql
CREATE DATABASE IF NOT EXISTS twitch_api_django
CHARACTER SET utf8mb4;
```

Se ha utilizado `IF NOT EXISTS` para evitar errores si la base de datos ya existe.

### Creación del modelo de usuarios

El modelo `User` se ha definido en el archivo `users/models.py`.

Este modelo representa a los usuarios registrados en la aplicación y contiene los siguientes campos:

| Campo | Tipo | Descripción |
|---|---|---|
| id | BigAutoField | Identificador único del usuario, generado automáticamente por Django. |
| username | CharField(50) | Nombre de usuario, con una longitud mínima de 3 caracteres y valor único. |
| email | EmailField(255) | Dirección de correo electrónico, con valor único. |
| created_at | DateTimeField | Fecha y hora de creación del registro. |

Los campos `username` y `email` tienen una restricción de unicidad para evitar que dos usuarios puedan registrarse con el mismo nombre o dirección de correo electrónico.

Además, se ha utilizado `auto_now_add=True` en `created_at` para registrar automáticamente la fecha de creación del usuario.

### Creación del modelo de streamers favoritos

El modelo `FavoriteStreamer` se ha definido en el archivo `favorites/models.py`.

Este modelo permite almacenar los streamers que cada usuario añade a su lista de favoritos.

Sus campos son:

| Campo | Tipo | Descripción |
|---|---|---|
| id | BigAutoField | Identificador único del favorito. |
| user | ForeignKey | Relación con el usuario al que pertenece el favorito. |
| twitch_login | CharField(25) | Nombre de inicio de sesión del streamer en Twitch. |
| created_at | DateTimeField | Fecha y hora en la que se añadió el favorito. |

El campo `user` establece una relación de clave foránea con el modelo `User`. Se ha utilizado `on_delete=models.CASCADE`, de manera que al eliminar un usuario también se eliminan sus streamers favoritos asociados.

Además, se ha definido una restricción `UniqueConstraint` sobre los campos `user` y `twitch_login`. De esta manera, un mismo usuario no puede añadir dos veces el mismo streamer a su lista de favoritos.

También se ha añadido un validador para comprobar que el nombre de usuario de Twitch únicamente contiene letras, números y guiones bajos.

### Migraciones de Django

Una vez definidos los modelos, se han utilizado las migraciones de Django para generar y aplicar los cambios en la estructura de la base de datos.

Los comandos utilizados son:

```bash
python manage.py makemigrations
python manage.py migrate
```

Las migraciones permiten mantener sincronizados los modelos definidos en Python con las tablas de MySQL, evitando tener que crear manualmente cada tabla y sus relaciones.

## 4.3. Desarrollo de la API

Una vez configurada la base de datos y el entorno de trabajo, se procedió al desarrollo de la API utilizando Django REST Framework.

La aplicación se organizó en diferentes módulos para separar la gestión de usuarios, los streamers favoritos, la comunicación con Twitch y la validación de los datos.

### 4.3.1. Configuración principal de la aplicación

El archivo `config/settings.py` contiene la configuración general del proyecto.

En este archivo se han registrado las aplicaciones desarrolladas (`core`, `users`, `favorites` y `twitch`), junto con las aplicaciones necesarias de Django y Django REST Framework.

También se ha configurado la conexión con MySQL, la carga de las variables de entorno y la configuración de drf-spectacular para generar la documentación de la API.

Por otro lado, el archivo `config/urls.py` registra las rutas principales de la aplicación y conecta las URLs de cada módulo.

### 4.3.2. Gestión de usuarios

La gestión de usuarios se ha implementado en la aplicación `users`, separando el modelo, el serializer, las vistas y las rutas.

En `users/models.py` se define el modelo `User`, mientras que en `users/serializers.py` se utiliza `UserSerializer` para validar los datos recibidos y controlar los campos que se devuelven en las respuestas.

Para implementar las operaciones CRUD se ha utilizado `ModelViewSet`, que proporciona las acciones habituales de creación, consulta, actualización y eliminación de registros.

Las funcionalidades desarrolladas son:

- **Crear un usuario:** permite registrar un nuevo usuario mediante una petición POST. Si se crea correctamente, devuelve sus datos con un código de estado `201 Created`.

- **Consultar todos los usuarios:** permite obtener el listado de usuarios registrados mediante una petición GET.

- **Consultar un usuario:** permite recuperar la información de un usuario concreto utilizando su identificador.

- **Actualizar un usuario:** permite modificar los datos de un usuario mediante peticiones PUT o PATCH. En el caso de PATCH, solo se modifican los campos enviados.

- **Eliminar un usuario:** permite eliminar un usuario mediante su identificador. Si la operación se realiza correctamente, devuelve el código `204 No Content`.

Para evitar registros duplicados se ha añadido una gestión de errores mediante `IntegrityError` y transacciones de base de datos. Si se intenta registrar un usuario con un nombre de usuario o correo electrónico que ya existe, la API devuelve un código `409 Conflict`.

También se comprueba que el usuario exista antes de consultar, actualizar o eliminar sus datos. Si no se encuentra, se devuelve un código `404 Not Found`.

Además, se ha añadido una validación para evitar que se envíe una petición PATCH sin ningún campo que modificar. En ese caso, la API devuelve un código `400 Bad Request`.

### 4.3.3. Gestión de streamers favoritos

La gestión de los streamers favoritos se ha desarrollado en la aplicación `favorites`.

El modelo `FavoriteStreamer` establece una relación con el modelo `User`, permitiendo que cada usuario tenga su propia lista de streamers favoritos.

Para gestionar los datos se ha utilizado `FavoriteSerializer`, que valida el nombre de usuario de Twitch y lo convierte a minúsculas antes de guardarlo.

La aplicación permite realizar las siguientes operaciones:

**Añadir un streamer favorito**

Se realiza una petición POST enviando el nombre de usuario del streamer en formato JSON.

Antes de guardar el registro, la API realiza las siguientes comprobaciones:

1. Se comprueba que el usuario al que se quiere asociar el favorito existe en la base de datos.
2. Se valida que el nombre de usuario del streamer cumple el formato establecido. Solo se permiten letras, números y guiones bajos, con una longitud máxima de 25 caracteres.
3. Se convierte el nombre de usuario a minúsculas para evitar diferencias entre nombres escritos con mayúsculas y minúsculas.
4. Se consulta la API de Twitch para comprobar que el streamer existe.
5. Si todas las comprobaciones son correctas, se guarda el streamer favorito en MySQL.

Si se intenta añadir un streamer que ya está registrado como favorito del mismo usuario, la API devuelve un código `409 Conflict`.

Si el streamer no existe en Twitch, se devuelve un código `404 Not Found`.

**Consultar los streamers favoritos**

Se realiza una petición GET para recuperar los streamers favoritos asociados a un usuario.

La API comprueba que el usuario existe y devuelve sus favoritos ordenados por fecha de creación.

**Eliminar un streamer favorito**

Se realiza una petición DELETE utilizando el identificador del usuario y el nombre de inicio de sesión del streamer.

Si el favorito existe, se elimina correctamente y se devuelve un código `204 No Content`. Si no se encuentra, la API devuelve un código `404 Not Found`.

### 4.3.4. Consulta de información de Twitch

La aplicación `twitch` contiene los endpoints encargados de consultar información de los streamers directamente desde la API oficial de Twitch.

Se han desarrollado dos funcionalidades principales:

**Consultar información de un streamer**

Permite obtener información de un streamer concreto a partir de su nombre de usuario de Twitch.

La API consulta el perfil del streamer y devuelve información como su identificador, nombre de usuario y nombre visible. También comprueba si se encuentra transmitiendo en directo y, en ese caso, devuelve información de la emisión.

**Consultar el estado de los streamers favoritos**

Permite obtener información actualizada de todos los streamers favoritos de un usuario.

Para ello, primero se comprueba que el usuario existe en MySQL y se recuperan los nombres de sus streamers favoritos. Posteriormente, se consultan sus perfiles y su estado de actividad en Twitch.

La respuesta incluye los siguientes datos:

- Identificador del streamer en Twitch
- Nombre de inicio de sesión
- Nombre visible
- Estado de conexión 
- Título de la transmisión
- Categoría o juego
- Número de espectadores

### 4.3.5. Comunicación con la API de Twitch

La comunicación con Twitch se ha agrupado en el archivo `twitch/services.py`, separando las peticiones HTTP de las vistas de Django.

Para acceder a la API oficial de Twitch se utiliza un sistema de autenticación mediante un App Access Token. Este token se obtiene utilizando las credenciales de la aplicación, que se encuentran almacenadas en el archivo `.env`.

El servicio implementa las siguientes funcionalidades:

**Obtención del token de acceso**

Se realiza una petición POST al endpoint de autenticación de Twitch para obtener un token de acceso.

El token se almacena temporalmente en memoria junto con su fecha de expiración, evitando solicitar uno nuevo en cada petición.

Además, se renueva cuando está próximo a caducar.

**Consulta de información de los streamers**

Para obtener información se utilizan los endpoints de Twitch Helix correspondientes a los usuarios y las emisiones en directo.

Se realizan dos consultas independientes:

- Una para recuperar los perfiles de los usuarios.
- Otra para obtener los streamers que están transmitiendo en directo.

Posteriormente, ambas respuestas se relacionan mediante el nombre de usuario para determinar el estado de cada streamer.

**Gestión de errores y peticiones**

Las peticiones se realizan utilizando la biblioteca `requests`, estableciendo un tiempo máximo de espera de 10 segundos para evitar que la aplicación quede esperando indefinidamente una respuesta.

También se ha implementado un mecanismo para renovar el token y repetir una petición cuando Twitch devuelve un código `401 Unauthorized`.

Por último, las consultas se realizan por bloques de hasta 100 nombres de usuario, respetando el límite de logins permitido por la API de Twitch.

### 4.3.6. Validación de datos y gestión de errores

Para validar los datos recibidos se han utilizado los serializers de Django REST Framework.

En `users/serializers.py` se define `UserSerializer`, que comprueba el formato del nombre de usuario y del correo electrónico.

En `favorites/serializers.py` se define `FavoriteSerializer`, que valida el nombre de usuario de Twitch y lo convierte a minúsculas.

Por otro lado, en `twitch/serializers.py` se define `StreamerInfoSerializer`, que establece la estructura de los datos devueltos por la API externa.

También se ha implementado una gestión personalizada de excepciones en `core/exceptions.py`, que permite adaptar algunas respuestas de error a las necesidades de la aplicación.

Los principales códigos HTTP utilizados son:

| Código HTTP | Descripción |
|---|---|
| `200 OK` | La petición se ha realizado correctamente. |
| `201 Created` | El usuario o streamer favorito se ha creado correctamente. |
| `204 No Content` | El usuario o streamer favorito se ha eliminado correctamente. |
| `400 Bad Request` | Los datos enviados no cumplen las validaciones establecidas. |
| `404 Not Found` | El usuario, streamer o favorito solicitado no existe. |
| `409 Conflict` | Se intenta registrar un usuario o favorito que ya existe. |
| `502 Bad Gateway` | Se ha producido un error al comunicarse con Twitch. |

### 4.3.7. Documentación de la API

Se ha configurado Swagger UI para disponer de una interfaz interactiva desde la que consultar las rutas, los métodos HTTP, los parámetros y las respuestas de la API.

La documentación se encuentra disponible en:

```text
http://127.0.0.1:8000/docs/
```

![Documentación Swagger UI](images/server.png)

# 5. Pruebas

Una vez finalizado el desarrollo, se han preparado diferentes pruebas para comprobar el funcionamiento de los endpoints.

Se ha utilizado Bruno para realizar peticiones manuales y pytest junto con pytest-django para comprobar automáticamente las operaciones principales de la API.

Se han probado tanto las operaciones habituales como diferentes situaciones de error, verificando los códigos de estado HTTP y los datos devueltos.

## 5.1. Gestión de usuarios

### 5.1.1. Crear usuario

Se realiza una petición POST para registrar un nuevo usuario. En el cuerpo de la petición se envían los datos necesarios en formato JSON, como el nombre de usuario y el correo electrónico.

![Creación usuario](images/create-user.png)

Si se intenta registrar un usuario utilizando un nombre de usuario o correo electrónico que ya existe en la base de datos, la API detecta la duplicidad y devuelve un código `409 Conflict`.

![Creación usuario duplicado](images/create-user-exist.png)

También se comprueba que los datos enviados cumplen las validaciones establecidas. Por ejemplo, si se introduce un correo electrónico con un formato incorrecto, la API rechaza la petición y devuelve un código `400 Bad Request`.

![Creación de usuario inválido](images/create-user-invalid.png)

### 5.1.2. Listar usuarios

Se realiza una petición GET para obtener el listado de usuarios registrados. La API devuelve los usuarios almacenados en la base de datos.

![Listado de usuarios en Bruno](images/check-users.png)

![Listado de favoritos en MySQL Workbench](images/list-mysqlwb.png)

### 5.1.3. Consultar usuario

Se realiza una petición GET utilizando el identificador de un usuario para consultar su información individual.

Si se realiza la misma petición utilizando un identificador que no existe, la API devuelve un código `404 Not Found`.

![Consultar usuario inexistente](images/check-incorrect-user.png)

### 5.1.4. Actualizar usuario

Se realiza una petición PATCH para modificar parcialmente los datos de un usuario existente.

Se comprueba que únicamente se modifican los campos enviados en la petición.

![Actualización de usuario](images/update-user.png)

También se comprueba que una petición PATCH sin campos que actualizar devuelve un código `400 Bad Request`.

![Actualización sin datos](images/update-empty.png)

### 5.1.5. Eliminar usuario

Se realiza una petición DELETE utilizando el identificador del usuario que se desea eliminar.

Si la operación se realiza correctamente, la API devuelve un código `204 No Content`.

![Eliminación de usuario](images/delete-user.png)

Si se intenta eliminar un usuario inexistente, la API devuelve un código `404 Not Fpund`.

![Eliminación de usuario inexistente](images/delete-invalid.png)

## 5.2. Gestión de streamers favoritos

### 5.2.1. Añadir favorito

Se realiza una petición POST para añadir un streamer a la lista de favoritos de un usuario, enviando el nombre del streamer en formato JSON.

Se comprueba que el favorito se crea correctamente y queda asociado al usuario correspondiente.

![Añadir favorito](images/create-favorite.png)

Si se intenta añadir nuevamente un streamer que ya está registrado como favorito del mismo usuario, la aplicación detecta que el registro está duplicado y devuelve un código `409 Conflict`.

![Añadir favorito duplicado](images/create-favorite-exist.png)

También se comprueba que no se pueden añadir nombres que no cumplen el formato establecido.

![Streamer inválido](images/favorite-invalid.png)

### 5.2.2. Listar favoritos

Se realiza una petición GET para consultar los streamers favoritos asociados a un usuario.

Se comprueba que la API devuelve los favoritos almacenados y que estos pertenecen al usuario indicado.

![Listado de favoritos](images/check-favorites-user.png)

![Listado de favoritos amplio](images/check-favorites-user-2.png)

### 5.2.3. Eliminar favorito

Se realiza una petición DELETE para eliminar un streamer de la lista de favoritos de un usuario.

Si el registro existe, se elimina correctamente y la API devuelve un código `204 No Content`.

![Eliminación de favorito](images/delete-favorite.png)

![Listado de favoritos después de borrar](images/check-favorites-after-delete.png)

## 5.3. Consulta de información de streamers

En este apartado se comprueba la integración con la API oficial de Twitch.

A diferencia de las operaciones anteriores, estas consultas permiten obtener información externa que no se almacena directamente en la base de datos de la aplicación.

### 5.3.1. Consultar información de un streamer

Se realiza una petición GET para obtener información de un streamer concreto a partir de su nombre de usuario de Twitch.

La aplicación consulta la API externa y devuelve los datos del perfil, incluyendo el identificador, el nombre de usuario y el nombre visible.

También se comprueba si el streamer se encuentra transmitiendo en directo. En ese caso, se obtiene información adicional de la emisión, como el título, la categoría del juego y el número de espectadores.

![Información de un streamer](images/streamer-info.png)

### 5.3.2. Consultar información de los streamers favoritos

Se realiza una petición GET para obtener información de los streamers favoritos de un usuario.

La aplicación recupera primero los favoritos almacenados en MySQL y posteriormente consulta la información correspondiente en Twitch.

De esta forma, se obtiene una visión conjunta de los streamers que sigue cada usuario y de su estado actual en la plataforma.

## 5.4. Pruebas automatizadas con pytest

Además de las pruebas manuales realizadas con Bruno, se han desarrollado pruebas automatizadas utilizando pytest y pytest-django.

Las pruebas se han distribuido entre las diferentes aplicaciones del proyecto:

- `users/tests.py`: comprueba la creación, consulta, actualización y eliminación de usuarios, así como los errores por duplicidad, datos incorrectos y usuarios inexistentes.
- `favorites/tests.py`: comprueba la creación de favoritos, la detección de duplicados, la validación de nombres, la consulta y la eliminación de favoritos.
- `twitch/tests.py`: comprueba la consulta de información de streamers, los errores de Twitch, los nombres no válidos y la consulta de los favoritos.

Para facilitar las pruebas se han definido fixtures compartidas en `conftest.py`.

Entre ellas se encuentra un cliente de API basado en `APIClient` y un usuario de prueba que se crea automáticamente para los tests que lo necesitan.

También se han utilizado mocks para simular algunas respuestas de Twitch. Esto permite comprobar el comportamiento de la aplicación sin depender de llamadas reales al servicio externo durante las pruebas.

Las pruebas se ejecutan mediante el siguiente comando:

```bash
pytest
```

![Ejecución de pytest en la terminal](images/tests-passed.png)

# 6. Observaciones

Las observaciones realizadas durante el desarrollo de la tarea son las siguientes:

- Se ha tenido en cuenta la organización del código, la seguridad y la integridad de los datos.

- Se ha separado la lógica de cada funcionalidad en diferentes aplicaciones de Django. Esta organización permite mantener las responsabilidades diferenciadas y facilita la localización de posibles errores.

- Se han utilizado los modelos de Django para representar las entidades de la base de datos y las relaciones entre ellas. Las migraciones permiten mantener sincronizada la estructura de MySQL con los modelos definidos en Python.

- Para validar los datos recibidos se han utilizado serializers de Django REST Framework. De esta manera, se evita procesar información que no cumple los requisitos establecidos, como nombres de usuario incorrectos o correos electrónicos con un formato no válido.

- Las restricciones de la base de datos complementan las validaciones realizadas desde Python. Por ejemplo, las restricciones de unicidad evitan que se registren dos usuarios con el mismo nombre o correo electrónico, o que un usuario añada dos veces el mismo streamer a sus favoritos.

- Se han preparado pruebas manuales y automatizadas para comprobar tanto el funcionamiento habitual de los endpoints como las respuestas ante diferentes situaciones de error.

# 7. Conclusiones

Las conclusiones obtenidas tras la realización de la tarea son las siguientes:

- El desarrollo de este proyecto ha permitido implementar una API REST utilizando Django y Django REST Framework, integrando una base de datos MySQL y la API externa oficial de Twitch.

- Se han desarrollado las operaciones necesarias para gestionar usuarios y sus streamers favoritos, así como las consultas que permiten obtener información actualizada de los canales de Twitch.

- Se ha trabajado con modelos de Django, relaciones entre entidades, serializers, ViewSets, vistas basadas en clases, validación de datos y gestión de errores HTTP.

- La implementación también ha permitido trabajar con servicios externos, gestionar tokens de autenticación y generar documentación automática mediante OpenAPI y Swagger.

- Se han preparado pruebas automatizadas con pytest y pruebas manuales mediante Bruno para comprobar el comportamiento de los diferentes endpoints.

En conjunto, el proyecto ha servido para profundizar en el desarrollo backend con Django, aplicar los conceptos relacionados con el diseño de APIs REST y trabajar con bases de datos relacionales e integraciones con servicios externos. Además, ha permitido trasladar las funcionalidades de una implementación anterior desarrollada con FastAPI a Django, utilizando las herramientas y características propias de este framework.

# 8. Bibliografía y recursos utilizados

## 8.1. Documentación técnica

- **Python.** Documentación oficial del lenguaje de programación Python.  
  https://docs.python.org/3/

- **Django.** Documentación oficial del framework utilizado para desarrollar la aplicación backend.  
  https://docs.djangoproject.com/

- **Django REST Framework.** Documentación oficial de la biblioteca utilizada para desarrollar la API REST.  
  https://www.django-rest-framework.org/

- **drf-spectacular.** Documentación de la biblioteca utilizada para generar el esquema OpenAPI y la documentación Swagger.  
  https://drf-spectacular.readthedocs.io/

- **pytest.** Documentación oficial del framework utilizado para realizar las pruebas automatizadas.  
  https://docs.pytest.org/

- **pytest-django.** Documentación de la integración de pytest con Django.  
  https://pytest-django.readthedocs.io/

## 8.2. Uso de inteligencia artificial

Durante el desarrollo del proyecto se ha utilizado **ChatGPT (de OpenAI)** y **Claude (de Anthropic)**, como herramienta de apoyo.

La inteligencia artificial se ha utilizado principalmente para:

- Resolver dudas relacionadas con Python, Django, Django REST Framework y el desarrollo de APIs REST
- Comprender conceptos técnicos relacionados con los modelos, serializers, ViewSets y vistas basadas en clases
- Obtener ayuda para solucionar errores durante el desarrollo y las pruebas
- Consultar aspectos relacionados con la conexión de Django con MySQL
- Comprender la integración con la API oficial de Twitch y la gestión de los tokens de autenticación
- Mejorar la organización y estructura del proyecto
- Revisar el código y la documentación para detectar posibles mejoras
- Obtener ayuda para preparar la documentación técnica del proyecto

Las propuestas y explicaciones proporcionadas por la herramienta se han utilizado como apoyo durante el desarrollo, revisando y adaptando el contenido al código implementado.

**Herramientas de inteligencia artificial utilizada:** 

ChatGPT (OpenAI), https://chatgpt.com/

Claude (Anthropic), https://claude.ai/
