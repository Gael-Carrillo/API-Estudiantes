# API REST con Flask + MySQL
## Unidad 3 - Aplicaciones Web Orientadas a Servicios

---

## Requisitos previos

- Python 3.10 o superior
- MySQL 8.0 o superior
- MySQL Workbench (recomendado)
- Postman (para probar la API)

---

## Instalación paso a paso

### 1. Crear entorno virtual

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar MySQL

Abre MySQL Workbench o la terminal de MySQL y ejecuta:

```sql
CREATE DATABASE mi_api_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'flask_user'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON mi_api_db.* TO 'flask_user'@'localhost';
FLUSH PRIVILEGES;
```

O ejecuta directamente el archivo completo:
```bash
mysql -u root -p < crear_base_de_datos.sql
```

### 4. Configurar el archivo .env

Edita el archivo `.env` con tus datos de MySQL:

```
DATABASE_URL=mysql+pymysql://flask_user:password123@localhost:3306/mi_api_db
SECRET_KEY=cambia-esto-por-una-clave-segura
JWT_SECRET_KEY=cambia-esto-tambien
```

### 5. Ejecutar la aplicación

```bash
python run.py
```

Verás:
```
==================================================
  Tablas creadas/verificadas correctamente
  Servidor iniciado en http://localhost:5000
  Documentacion en  http://localhost:5000/docs/
==================================================
```

---

## Endpoints disponibles

### General
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | / | Bienvenida |
| GET | /health | Estado de la API |
| GET | /docs/ | Documentación Swagger |

### Estudiantes
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | /api/estudiantes/ | Listar todos |
| POST | /api/estudiantes/ | Crear nuevo |
| GET | /api/estudiantes/{id} | Obtener uno |
| PUT | /api/estudiantes/{id} | Actualizar |
| DELETE | /api/estudiantes/{id} | Desactivar (soft delete) |

### Materias
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | /api/materias/ | Listar todas |
| POST | /api/materias/ | Crear nueva |
| GET | /api/materias/{id} | Obtener una |
| PUT | /api/materias/{id} | Actualizar |
| DELETE | /api/materias/{id} | Eliminar |

### Calificaciones
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | /api/calificaciones/ | Listar todas |
| POST | /api/calificaciones/ | Registrar calificación |
| GET | /api/estudiantes/{id}/kardex | Kardex con estadísticas |
| DELETE | /api/calificaciones/{id} | Eliminar calificación |

### Autenticación JWT
| Método | URL | Descripción |
|--------|-----|-------------|
| POST | /api/auth/registro | Registrar usuario |
| POST | /api/auth/login | Login → obtener token |
| GET | /api/auth/perfil | Perfil (requiere token) |
| GET | /api/auth/usuarios | Listar usuarios (solo admin) |

---

## Ejemplos de uso con Postman

### 1. Crear un estudiante
```
POST http://localhost:5000/api/estudiantes/
Content-Type: application/json

{
  "matricula": "ITIC2024001",
  "nombre": "Ana",
  "apellido": "García López",
  "email": "ana.garcia@universidad.edu.mx",
  "carrera": "ITIC",
  "semestre": 5
}
```

### 2. Registrar un usuario
```
POST http://localhost:5000/api/auth/registro
Content-Type: application/json

{
  "username": "admin",
  "email": "admin@escuela.mx",
  "password": "MiPassword123",
  "rol": "admin"
}
```

### 3. Hacer login
```
POST http://localhost:5000/api/auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "MiPassword123"
}
```

### 4. Usar una ruta protegida
```
GET http://localhost:5000/api/auth/perfil
Authorization: Bearer <token_obtenido_en_login>
```

### 5. Crear una materia
```
POST http://localhost:5000/api/materias/
Content-Type: application/json

{
  "clave": "ITIC301",
  "nombre": "Bases de Datos",
  "creditos": 5,
  "docente": "Dr. García"
}
```

### 6. Registrar una calificación
```
POST http://localhost:5000/api/calificaciones/
Content-Type: application/json

{
  "estudiante_id": 1,
  "materia_id": 1,
  "calificacion": 87.5,
  "periodo": "2024-1"
}
```

### 7. Ver kardex de un estudiante
```
GET http://localhost:5000/api/estudiantes/1/kardex
```

---

## Estructura del proyecto

```
mi_api/
├── app/
│   ├── __init__.py          # Inicializa Flask, MySQL, JWT, Swagger
│   ├── config.py            # Configuración (lee el .env)
│   ├── models/
│   │   ├── __init__.py      # Importa todos los modelos
│   │   ├── estudiante.py    # Tabla estudiantes
│   │   ├── materia.py       # Tabla materias
│   │   ├── calificacion.py  # Tabla calificaciones
│   │   └── usuario.py       # Tabla usuarios
│   └── routes/
│       ├── __init__.py      # Rutas generales (/, /health)
│       ├── estudiantes.py   # CRUD estudiantes
│       ├── materias.py      # CRUD materias
│       ├── calificaciones.py # Calificaciones y kardex
│       └── auth.py          # Registro, login, JWT
├── .env                     # Variables de entorno (NO subir a Git)
├── .gitignore
├── crear_base_de_datos.sql  # Script SQL para MySQL
├── requirements.txt
├── README.md
└── run.py                   # Punto de entrada
```

---

## Solución de problemas comunes

**Error: `ModuleNotFoundError: No module named 'pymysql'`**
```bash
pip install PyMySQL
```

**Error: `Access denied for user 'flask_user'@'localhost'`**
- Verifica que creaste el usuario en MySQL correctamente
- Asegúrate que la contraseña en `.env` coincide con la del usuario MySQL

**Error: `Can't connect to MySQL server`**
- Verifica que MySQL esté corriendo
- En Windows: Revisa en Servicios que "MySQL80" esté iniciado

**Las tablas no se crean**
- Asegúrate que la base de datos `mi_api_db` existe antes de ejecutar `run.py`
- Verifica la cadena de conexión en `.env`
