from flask import Blueprint, render_template, redirect, url_for, flash, request # <-- Importar request
from flask_login import login_required, current_user
from ..models import Servicio, Comentario, db # <-- Importar Comentario
from datetime import datetime

servicios_bp = Blueprint('servicios', __name__)

@servicios_bp.route('/')
@login_required
def listar_servicios():
    # Usaremos esta ruta como lista principal que enlaza a los detalles
    servicios = Servicio.query.all()
    # Asegúrate de que el template ahora se llama servicios_list.html o similar
    return render_template('servicios_list.html', servicios=servicios)


@servicios_bp.route('/<int:id>')
@login_required
def ver_servicio(id):
    servicio = Servicio.query.get_or_404(id)
    # Los comentarios se obtienen directamente de servicio.comentarios
    return render_template('servicio_detalle.html', servicio=servicio)


@servicios_bp.route('/comentar/<int:servicio_id>', methods=['POST'])
@login_required
def agregar_comentario(servicio_id):
    servicio = Servicio.query.get_or_404(servicio_id)
    
    calificacion = request.form.get('calificacion')
    texto = request.form.get('texto')
    
    if calificacion and texto:
        nuevo_comentario = Comentario(
            usuario_id=current_user.id,
            servicio_id=servicio_id,
            calificacion=int(calificacion),
            texto=texto
        )
        db.session.add(nuevo_comentario)
        db.session.commit()
        flash('¡Gracias por tu comentario y calificación!', 'success')
    else:
        flash('La calificación y el comentario no pueden estar vacíos.', 'danger')
        
    return redirect(url_for('servicios.ver_servicio', id=servicio_id))