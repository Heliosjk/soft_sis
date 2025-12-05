from . import db
from datetime import datetime
from flask_login import UserMixin
from . import login_manager

# CLASE USUARIO (Debe tener 4 espacios de sangría para sus atributos)
class Usuario(UserMixin, db.Model):
    # Asegúrate de que TODAS las líneas aquí abajo comiencen con 4 espacios
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(255))
    rol = db.Column(db.String(20), default='cliente')

@login_manager.user_loader
def load_user(id):
    return Usuario.query.get(int(id))

# CLASE SERVICIO
class Servicio(db.Model):
    # Asegúrate de que TODAS las líneas aquí abajo comiencen con 4 espacios
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150))
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float)

class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    servicio_id = db.Column(db.Integer, db.ForeignKey('servicio.id'))
    
    # Nuevos campos para Pagos (Módulo 9)
    monto_total = db.Column(db.Float) # Nuevo campo
    metodo_pago = db.Column(db.String(50), nullable=True) # Nuevo campo
    estado_pago = db.Column(db.String(20), default='PENDIENTE') # Nuevo campo: PENDIENTE, PAGADO, FALLIDO
    
    fecha_reserva = db.Column(db.DateTime, default=datetime.utcnow)
    estado = db.Column(db.String(20), default='PENDIENTE') # PENDIENTE, CONFIRMADA, CANCELADA

    usuario = db.relationship('Usuario')
    servicio = db.relationship('Servicio')


# ... (Clase Usuario, Servicio y Reserva existentes) ...

# --- MODULO PROVEEDORES (NUEVO) ---
class Proveedor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), unique=True)
    contacto = db.Column(db.String(100))
    tipo_servicio = db.Column(db.String(50)) # Ejemplo: Hospedaje, Transporte, Guía
    
    # Relación con Recursos (Un Proveedor tiene muchos Recursos)
    recursos = db.relationship('Recurso', backref='proveedor', lazy='dynamic')

# --- MODULO RECURSOS (NUEVO) ---
class Recurso(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150)) # Ejemplo: "Vehículo Bus #5", "Guía Juan Pérez"
    tipo = db.Column(db.String(50)) # Ejemplo: Vehículo, Guía, Habitación
    estado = db.Column(db.String(20), default='Disponible')
    
    # Clave Foránea: Asocia este recurso a un Proveedor
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedor.id'))

# --- MODULO COMENTARIOS (NUEVO) ---
class Comentario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    servicio_id = db.Column(db.Integer, db.ForeignKey('servicio.id'))
    
    calificacion = db.Column(db.Integer) # Valor numérico de 1 a 5
    texto = db.Column(db.Text)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones para acceder al nombre del usuario y servicio fácilmente
    usuario = db.relationship('Usuario', backref='comentarios')
    servicio = db.relationship('Servicio', backref='comentarios')