from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Reserva, Servicio, db
from datetime import datetime

reservas_bp = Blueprint('reservas', __name__)

@reservas_bp.route('/reservar/<int:id>')
@login_required
def reservar(id):
    servicio = Servicio.query.get_or_404(id)
    
    nueva_reserva = Reserva(
        usuario_id=current_user.id,
        servicio_id=servicio.id,
        monto_total=servicio.precio, # Monto es igual al precio del servicio
        fecha_reserva=datetime.utcnow(),
        estado='PENDIENTE', # PENDIENTE de pago
        estado_pago='PENDIENTE'
    )
    
    db.session.add(nueva_reserva)
    db.session.commit()
    
    flash(f'Reserva de "{servicio.nombre}" creada. Proceda al pago.', 'info')
    
    # Redirige a la nueva ruta de pago
    return redirect(url_for('payments.checkout', reserva_id=nueva_reserva.id))


@reservas_bp.route('/mis-reservas')
@login_required
def mis_reservas():
    # Asegúrate de usar .all() o .order_by() si quieres ordenarlas por fecha
    reservas = Reserva.query.filter_by(usuario_id=current_user.id).all()
    return render_template('mis_reservas.html', reservas=reservas)