# app/routes/calificaciones.py
from flask import Blueprint, jsonify, request
from app import db
from app.models.calificacion import Calificacion
from app.models.estudiante import Estudiante
from app.models.materia import Materia

cal_bp = Blueprint('calificaciones', __name__, url_prefix='/api')


# ─── KARDEX: GET /api/estudiantes/<id>/kardex ─────────────────────────
@cal_bp.route("/estudiantes/<int:id>/kardex", methods=["GET"])
def obtener_kardex(id):
    """
    Obtiene el kardex completo de un estudiante con estadísticas
    ---
    tags:
      - Calificaciones
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID del estudiante
    responses:
      200:
        description: Kardex con estadísticas del estudiante
      404:
        description: Estudiante no encontrado
    """
    estudiante = Estudiante.query.get_or_404(id, description="Estudiante no encontrado")
    calificaciones = Calificacion.query.filter_by(estudiante_id=id).all()

    if not calificaciones:
        return jsonify({
            "estudiante": estudiante.to_dict(),
            "mensaje": "Sin calificaciones registradas",
            "calificaciones": []
        }), 200

    # Calcular estadísticas
    valores = [float(c.calificacion) for c in calificaciones]
    promedio = sum(valores) / len(valores)
    materias_aprobadas = sum(1 for v in valores if v >= 60)

    return jsonify({
        "estudiante": estudiante.to_dict(),
        "estadisticas": {
            "promedio_general": round(promedio, 2),
            "total_materias": len(calificaciones),
            "materias_aprobadas": materias_aprobadas,
            "materias_reprobadas": len(calificaciones) - materias_aprobadas,
            "calificacion_maxima": max(valores),
            "calificacion_minima": min(valores),
            "estatus": "Regular" if promedio >= 70 else "En riesgo"
        },
        "calificaciones": [c.to_dict() for c in calificaciones]
    }), 200


# ─── CREATE: POST /api/calificaciones/ ────────────────────────────────
@cal_bp.route("/calificaciones/", methods=["POST"])
def registrar_calificacion():
    """
    Registra una nueva calificación
    ---
    tags:
      - Calificaciones
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            estudiante_id: {type: integer, example: 1}
            materia_id: {type: integer, example: 1}
            calificacion: {type: number, example: 85.5}
            periodo: {type: string, example: "2024-1"}
    responses:
      201:
        description: Calificación registrada
      400:
        description: Datos inválidos
      404:
        description: Estudiante o materia no encontrada
    """
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    campos = ["estudiante_id", "materia_id", "calificacion"]
    for campo in campos:
        if campo not in datos:
            return jsonify({"error": f"El campo '{campo}' es requerido"}), 400

    # Validar rango de calificación
    cal = float(datos["calificacion"])
    if not (0 <= cal <= 100):
        return jsonify({"error": "La calificación debe estar entre 0 y 100"}), 400

    # Verificar que existen el estudiante y la materia
    if not Estudiante.query.get(datos["estudiante_id"]):
        return jsonify({"error": "Estudiante no encontrado"}), 404
    if not Materia.query.get(datos["materia_id"]):
        return jsonify({"error": "Materia no encontrada"}), 404

    nueva = Calificacion(
        estudiante_id=datos["estudiante_id"],
        materia_id=datos["materia_id"],
        calificacion=cal,
        periodo=datos.get("periodo", "2024-1")
    )

    db.session.add(nueva)
    db.session.commit()

    return jsonify({
        "mensaje": "Calificación registrada exitosamente",
        "calificacion": nueva.to_dict()
    }), 201


# ─── READ ALL: GET /api/calificaciones/ ───────────────────────────────
@cal_bp.route("/calificaciones/", methods=["GET"])
def obtener_calificaciones():
    """
    Obtiene todas las calificaciones
    ---
    tags:
      - Calificaciones
    responses:
      200:
        description: Lista de calificaciones
    """
    calificaciones = Calificacion.query.all()
    return jsonify({
        "total": len(calificaciones),
        "calificaciones": [c.to_dict() for c in calificaciones]
    }), 200


# ─── DELETE: DELETE /api/calificaciones/<id> ──────────────────────────
@cal_bp.route("/calificaciones/<int:id>", methods=["DELETE"])
def eliminar_calificacion(id):
    """
    Elimina una calificación
    ---
    tags:
      - Calificaciones
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Calificación eliminada
      404:
        description: Calificación no encontrada
    """
    cal = Calificacion.query.get_or_404(id, description="Calificación no encontrada")
    db.session.delete(cal)
    db.session.commit()
    return jsonify({"mensaje": "Calificación eliminada"}), 200
