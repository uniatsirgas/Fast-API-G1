# User Entries – FastAPI Project

Proyecto simple con **FastAPI** que ofrece endpoints para **crear, listar, obtener, actualizar y borrar** usuarios.  
Almacenamiento en memoria (sin BD) para máxima simplicidad.

## Endpoints

- **POST /users**
  - Crea un usuario.
  - Body: `{ "username": "john", "email": "john@example.com", "full_name": "John Doe" }`
  - Respuesta 201: `User`

- **GET /users**
  - Lista todos los usuarios.

- **GET /users/{user_id}**
  - Obtiene un usuario por ID.

- **PUT /users/{user_id}**
  - Actualiza `email` y/o `full_name`.

- **DELETE /users/{user_id}**
  - Elimina un usuario por ID.

> Regla: `username` único (case-insensitive).

## Estructura
Ver carpeta `app/` (modelos, rutas, tests).

## Puesta en marcha

```bash
# (opcional) crear entorno
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
# source venv/bin/activate

pip install -r app/requirements.txt
uvicorn app.main:app --reload
