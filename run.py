# run.py - Ejecutar con: python run.py
from app import create_app, db
from app.models import Estudiante, Materia, Calificacion, Usuario

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        # Crea todas las tablas si no existen
        db.create_all()
        print("=" * 50)
        print("  Tablas creadas/verificadas correctamente")
        print("  Servidor iniciado en http://localhost:5000")
        print("  Documentacion en  http://localhost:5000/docs/")
        print("=" * 50)

    app.run(host='0.0.0.0', port=5000, debug=True)
