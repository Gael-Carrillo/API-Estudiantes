-- ============================================================
-- SCRIPT MYSQL - Unidad 3: API REST con Flask
-- Ejecutar en MySQL Workbench o terminal de MySQL
-- ============================================================
-- 1. Crear la base de datos
CREATE DATABASE IF NOT EXISTS mi_api_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- 2. Crear usuario para la app
CREATE USER IF NOT EXISTS 'flask_user'@'localhost' IDENTIFIED BY 'password123';

-- 3. Darle permisos
GRANT ALL PRIVILEGES ON mi_api_db.* TO 'flask_user'@'localhost';
FLUSH PRIVILEGES;

-- 4. Usar la base de datos
USE mi_api_db;

-- ============================================================
-- NOTA: SQLAlchemy crea las tablas automáticamente al ejecutar
-- python run.py. Este script es solo para referencia o si
-- prefieres crearlas manualmente.
-- ============================================================

-- Tabla de usuarios (autenticación)
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    rol VARCHAR(20) DEFAULT 'docente',
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion DATETIME DEFAULT NOW()
);

-- Tabla de estudiantes
CREATE TABLE IF NOT EXISTS estudiantes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    matricula VARCHAR(10) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    carrera VARCHAR(100) NOT NULL,
    semestre INT NOT NULL DEFAULT 1,
    fecha_registro DATETIME DEFAULT NOW(),
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de materias
CREATE TABLE IF NOT EXISTS materias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    clave VARCHAR(10) UNIQUE NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    creditos INT NOT NULL,
    docente VARCHAR(100)
);

-- Tabla de calificaciones (relación muchos a muchos entre estudiantes y materias)
CREATE TABLE IF NOT EXISTS calificaciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_id INT NOT NULL,
    materia_id INT NOT NULL,
    calificacion DECIMAL(5,2) NOT NULL,
    periodo VARCHAR(20),
    fecha_evaluacion DATE DEFAULT (CURRENT_DATE),
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
    FOREIGN KEY (materia_id) REFERENCES materias(id)
);
