# crear_db.py (Asegúrate que este script esté en la misma carpeta que run.py)
from run import app
from app import db

with app.app_context():
    # Esto busca todos los modelos definidos y los crea en la DB
    db.create_all() 
    print("¡Tablas creadas exitosamente en MySQL!")