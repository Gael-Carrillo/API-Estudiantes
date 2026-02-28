# app/routes/auth.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from app import db
from app.models.usuario import Usuario
from datetime import timedelta

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


# ─── REGISTRO: POST /api/auth/registro ────────────────────────────────
@auth_bp.route("/registro", methods=["POST"])
def registro():
    """
    Registra un nuevo usuario en el sistema
    ---
    tags:
      - Autenticación
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            username: {type: string, example: admin}
            email: {type: string, example: admin@escuela.mx}
            password: {type: string, example: MiPassword123}
            rol: {type: string, example: docente}
    responses:
      201:
        description: Usuario registrado exitosamente
      409:
        description: Username o email ya en uso
    """
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    campos = ["username", "email", "password"]
    for campo in campos:
        if campo not in datos or not datos[campo]:
            return jsonify({"error": f"El campo '{campo}' es requerido"}), 400

    if Usuario.query.filter_by(username=datos["username"]).first():
        return jsonify({"error": "El username ya está en uso"}), 409

    if Usuario.query.filter_by(email=datos["email"]).first():
        return jsonify({"error": "El email ya está en uso"}), 409

    usuario = Usuario(
        username=datos["username"],
        email=datos["email"],
        rol=datos.get("rol", "docente")
    )
    usuario.set_password(datos["password"])

    db.session.add(usuario)
    db.session.commit()

    return jsonify({
        "mensaje": "Usuario registrado exitosamente",
        "id": usuario.id,
        "username": usuario.username
    }), 201


# ─── LOGIN: POST /api/auth/login ──────────────────────────────────────
@auth_bp.route("/login", methods=["POST"])
def login():
    """
    Autentica al usuario y devuelve un token JWT
    ---
    tags:
      - Autenticación
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            username: {type: string, example: admin}
            password: {type: string, example: MiPassword123}
    responses:
      200:
        description: Login exitoso, retorna token JWT
      401:
        description: Credenciales inválidas
    """
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    usuario = Usuario.query.filter_by(username=datos.get("username")).first()

    if not usuario or not usuario.check_password(datos.get("password", "")):
        return jsonify({"error": "Credenciales inválidas"}), 401

    if not usuario.activo:
        return jsonify({"error": "Usuario desactivado"}), 403

    # Crear token con 24 horas de duración
    token = create_access_token(
        identity={"id": usuario.id, "rol": usuario.rol},
        expires_delta=timedelta(hours=24)
    )

    return jsonify({
        "token": token,
        "tipo": "Bearer",
        "expira_en": "24 horas",
        "usuario": {
            "id": usuario.id,
            "username": usuario.username,
            "rol": usuario.rol
        }
    }), 200


# ─── PERFIL: GET /api/auth/perfil ─────────────────────────────────────
@auth_bp.route("/perfil", methods=["GET"])
@jwt_required()
def perfil():
    """
    Obtiene el perfil del usuario autenticado (ruta protegida)
    ---
    tags:
      - Autenticación
    security:
      - Bearer: []
    responses:
      200:
        description: Perfil del usuario
      401:
        description: Token inválido o no proporcionado
    """
    identidad = get_jwt_identity()
    usuario = Usuario.query.get(identidad["id"])

    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404

    return jsonify({
        "usuario": usuario.to_dict(),
        "rol": identidad["rol"]
    }), 200


# ─── USUARIOS: GET /api/auth/usuarios ─────────────────────────────────
@auth_bp.route("/usuarios", methods=["GET"])
@jwt_required()
def listar_usuarios():
    """
    Lista todos los usuarios (solo para admins)
    ---
    tags:
      - Autenticación
    security:
      - Bearer: []
    responses:
      200:
        description: Lista de usuarios
      403:
        description: Acceso denegado (requiere rol admin)
    """
    identidad = get_jwt_identity()

    if identidad["rol"] != "admin":
        return jsonify({"error": "Acceso denegado. Solo administradores."}), 403

    usuarios = Usuario.query.all()
    return jsonify({
        "total": len(usuarios),
        "usuarios": [u.to_dict() for u in usuarios]
    }), 200
