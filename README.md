
# Twitch API with Django

REST API developed with **Django REST Framework** to manage users and their favourite Twitch streamers. The application uses **MySQL** to store data and the **official Twitch API** to retrieve streamer profiles and live streaming information.

## Features

- Create, retrieve, update and delete users
- Add streamers to each user's favourites list
- Retrieve and remove favourite streamers
- Retrieve information about individual Twitch streamers
- Check the live status of a user's favourite streamers
- Validate incoming data and handle errors using HTTP status codes
- Generate interactive API documentation using Swagger UI
- Run automated tests using pytest

## Technologies Used

- Python
- Django
- Django REST Framework
- MySQL
- mysqlclient
- Requests
- python-dotenv
- Twitch API
- drf-spectacular
- pytest
- pytest-django

## Project Structure

```text
master-02-assignment-django/
├── bruno-django/
├── config/
├── core/
├── docs/
├── favorites/
├── sql-scripts/
├── twitch/
├── users/
├── conftest.py
├── manage.py
├── pytest.ini
├── .env
├── .env.template
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10 or higher
- MySQL Server
- Git
- Credentials for an application registered on the Twitch Developer Console

## Installation and Configuration

### 1. Clone the repository

```bash
git clone https://github.com/abigarella-dev/master-02-assignment-django.git
cd master-02-assignment-django
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment:

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory based on `.env.template`.

Add your database credentials and Twitch application credentials:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=twitch_api_django

TWITCH_CLIENT_ID=your_client_id
TWITCH_CLIENT_SECRET=your_client_secret
```

### 5. Configure the database

Make sure MySQL Server is running.

Execute the SQL script located in `sql-scripts/` to create the database:

```sql
CREATE DATABASE IF NOT EXISTS twitch_api_django CHARACTER SET utf8mb4;
```

Then apply Django migrations to create the application tables:

```bash
python manage.py migrate
```

### 6. Run the application

Start the development server:

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

### 7. Run tests

Execute the automated tests with pytest:

```bash
pytest
```

## API Documentation

Interactive API documentation is available through Swagger UI:

```text
http://127.0.0.1:8000/docs/
```

## Main Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/users/` | Create a user |
| GET | `/users/` | Retrieve all users |
| GET | `/users/{id}/` | Retrieve a specific user |
| PUT/PATCH | `/users/{id}/` | Update a user |
| DELETE | `/users/{id}/` | Delete a user |
| POST | `/users/{user_id}/favorites/` | Add a favourite streamer |
| GET | `/users/{user_id}/favorites/` | Retrieve a user's favourite streamers |
| DELETE | `/users/{user_id}/favorites/{twitch_login}/` | Remove a favourite streamer |
| GET | `/twitch/streamers/{login}/` | Retrieve information about a streamer |
| GET | `/twitch/users/{user_id}/favorites/` | Retrieve information and live status of a user's favourite streamers |

## Project Documentation

The `bruno-django/` directory contains the Bruno collection used to test the API endpoints.

## Author

Alba Bigarella Martínez

Master's Degree in Web Application Development

Academic Year 2026–2027
