from flask import Blueprint, jsonify, request
from ..models import Servicio, Reserva, Usuario, db
api = Blueprint('api', __name__, url_prefix='/api')

# Creamos el Blueprint para la API, con prefijo /api/v1/
api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

# --- Función de Serialización (SQLAlchemy a JSON) ---
def serialize_servicio(servicio):
    """Convierte un objeto Servicio de la DB a un diccionario JSON."""
    return {
        'id': servicio.id,
        'nombre': servicio.nombre,
        'descripcion': servicio.descripcion,
        'precio': servicio.precio,
        'url_detalle': f'/servicios/{servicio.id}' # URL para acceder al detalle en la web
    }

# --- 1. GET /api/v1/servicios (Listar todos los servicios) ---
@api_bp.route('/servicios', methods=['GET'])
def get_servicios():
    # Consultar todos los servicios
    servicios = Servicio.query.all()
    
    # Serializar y retornar como JSON
    servicios_json = [serialize_servicio(s) for s in servicios]
    
    return jsonify(servicios_json)

# --- 2. GET /api/v1/servicios/<id> (Detalle de un servicio) ---
@api_bp.route('/servicios/<int:id>', methods=['GET'])
def get_servicio(id):
    servicio = Servicio.query.get(id)
    
    if servicio is None:
        # Retorna un error 404 si el servicio no existe
        return jsonify({'error': 'Servicio no encontrado'}), 404
        
    return jsonify(serialize_servicio(servicio))