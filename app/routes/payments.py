from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Reserva, db

payments_bp = Blueprint('payments', __name__, url_prefix='/pago')

# Pantalla de Checkout Simulado
@payments_bp.route('/checkout/<int:reserva_id>')
@login_required
def checkout(reserva_id):
    reserva = Reserva.query.get_or_404(reserva_id)
    
    # Verifica que el usuario sea dueño de la reserva y que aún esté pendiente
    if reserva.usuario_id != current_user.id or reserva.estado_pago == 'PAGADO':
        flash('Acceso denegado o reserva ya pagada.', 'danger')
        return redirect(url_for('reservas.mis_reservas'))
        
    return render_template('checkout.html', reserva=reserva)

# Simulación de Confirmación de Pago (POST)
@payments_bp.route('/confirmar/<int:reserva_id>', methods=['POST'])
@login_required
def confirmar_pago(reserva_id):
    reserva = Reserva.query.get_or_404(reserva_id)
    
    # Lógica simplificada de confirmación
    if reserva.usuario_id == current_user.id:
        reserva.estado_pago = 'PAGADO'
        reserva.estado = 'CONFIRMADA' # La reserva se confirma al pagar
        reserva.metodo_pago = 'Simulado' # Aquí iría Tarjeta, Efectivo, etc.
        db.session.commit()
        flash(f'¡Pago de la Reserva #{reserva.id} confirmado con éxito!', 'success')
        return redirect(url_for('reservas.mis_reservas'))
    
    flash('Error al procesar el pago.', 'danger')
    return redirect(url_for('reservas.mis_reservas'))