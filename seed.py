from run import app
from app import db, models

with app.app_context():
    # Crear servicio 1
    s1 = models.Servicio(nombre="Tour Montaña 7 Colores", descripcion="Caminata full day", precio=50.0)
    # Crear servicio 2
    s2 = models.Servicio(nombre="City Tour Nocturno", descripcion="Recorrido en bus y cena", precio=30.0)
    
    db.session.add(s1)
    db.session.add(s2)
    db.session.commit()
    print("Datos de prueba insertados.")