from flask import Blueprint, render_template, redirect, url_for, flash, abort, request
from flask_login import login_required, current_user
from ..models import Servicio, db, Usuario
from functools import wraps
from ..models import Servicio, db, Usuario, Proveedor, Recurso, Comentario
from ..models import Reserva, db # Asegúrate de tener Reserva
from sqlalchemy import func
from weasyprint import HTML # <-- Requiere pip install WeasyPrint (o ReportLab)
from flask import render_template, make_response # <-- make_response
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# --- 1. DECORADOR DE SEGURIDAD PARA ADMIN ---
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.rol != 'admin':
            flash("Acceso denegado: Se requiere rol de Administrador.")
            return redirect(url_for('servicios.listar_servicios'))
        return f(*args, **kwargs)
    return decorated_function

# --- 2. VISTA PRINCIPAL DEL DASHBOARD ---
@admin_bp.route('/')
@login_required
@admin_required
def panel():
    total_servicios = Servicio.query.count()
    total_usuarios = Usuario.query.count()
    # Más estadísticas aquí si las implementas (ej. total de reservas)
    return render_template('admin/dashboard.html', total_servicios=total_servicios, total_usuarios=total_usuarios)

# ... Aquí irán las rutas del CRUD de Servicios ...

# --- 3. LISTADO DE SERVICIOS (READ) ---
@admin_bp.route('/servicios', methods=['GET'])
@login_required
@admin_required
def crud_servicios():
    servicios = Servicio.query.all()
    return render_template('admin/servicios_crud.html', servicios=servicios)


# --- 4. CREAR/EDITAR SERVICIO (CREATE & UPDATE) ---
@admin_bp.route('/servicios/form', methods=['GET', 'POST'])
@admin_bp.route('/servicios/form/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def servicio_form(id=None):
    servicio = Servicio.query.get(id) if id else None
    
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        descripcion = request.form.get('descripcion')
        precio = request.form.get('precio')

        if servicio is None:
            # Crear
            nuevo_servicio = Servicio(nombre=nombre, descripcion=descripcion, precio=float(precio))
            db.session.add(nuevo_servicio)
            flash(f'Servicio "{nombre}" creado con éxito.')
        else:
            # Actualizar
            servicio.nombre = nombre
            servicio.descripcion = descripcion
            servicio.precio = float(precio)
            flash(f'Servicio "{nombre}" actualizado con éxito.')

        db.session.commit()
        return redirect(url_for('admin.crud_servicios'))
        
    return render_template('admin/servicio_form.html', servicio=servicio)


# --- 5. ELIMINAR SERVICIO (DELETE) ---
@admin_bp.route('/servicios/delete/<int:id>', methods=['POST'])
@login_required
@admin_required
def eliminar_servicio(id):
    servicio = Servicio.query.get_or_404(id)
    db.session.delete(servicio)
    db.session.commit()
    flash(f'Servicio "{servicio.nombre}" eliminado permanentemente.', 'warning')
    return redirect(url_for('admin.crud_servicios'))


# ==========================================================
#                      CRUD PROVEEDORES
# ==========================================================

@admin_bp.route('/proveedores', methods=['GET'])
@login_required
@admin_required
def crud_proveedores():
    proveedores = Proveedor.query.all()
    return render_template('admin/proveedores_crud.html', proveedores=proveedores)

@admin_bp.route('/proveedores/form', methods=['GET', 'POST'])
@admin_bp.route('/proveedores/form/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def proveedor_form(id=None):
    proveedor = Proveedor.query.get(id) if id else None
    
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        contacto = request.form.get('contacto')
        tipo_servicio = request.form.get('tipo_servicio')

        if proveedor is None:
            p = Proveedor(nombre=nombre, contacto=contacto, tipo_servicio=tipo_servicio)
            db.session.add(p)
            flash(f'Proveedor "{nombre}" creado con éxito.', 'success')
        else:
            proveedor.nombre = nombre
            proveedor.contacto = contacto
            proveedor.tipo_servicio = tipo_servicio
            flash(f'Proveedor "{nombre}" actualizado con éxito.', 'success')

        db.session.commit()
        return redirect(url_for('admin.crud_proveedores'))
        
    return render_template('admin/proveedor_form.html', proveedor=proveedor)

@admin_bp.route('/proveedores/delete/<int:id>', methods=['POST'])
@login_required
@admin_required
def eliminar_proveedor(id):
    proveedor = Proveedor.query.get_or_404(id)
    # Importante: Si tienes recursos asociados, debes decidir si eliminarlos o reasignarlos
    db.session.delete(proveedor)
    db.session.commit()
    flash(f'Proveedor "{proveedor.nombre}" eliminado permanentemente.', 'warning')
    return redirect(url_for('admin.crud_proveedores'))


# ==========================================================
#                       CRUD RECURSOS
# ==========================================================

@admin_bp.route('/recursos', methods=['GET'])
@login_required
@admin_required
def crud_recursos():
    recursos = Recurso.query.all()
    return render_template('admin/recursos_crud.html', recursos=recursos)

@admin_bp.route('/recursos/form', methods=['GET', 'POST'])
@admin_bp.route('/recursos/form/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def recurso_form(id=None):
    recurso = Recurso.query.get(id) if id else None
    proveedores = Proveedor.query.all() # Necesario para el campo de selección
    
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        tipo = request.form.get('tipo')
        estado = request.form.get('estado')
        proveedor_id = request.form.get('proveedor_id') # Viene del select/dropdown

        if recurso is None:
            # Crear
            r = Recurso(nombre=nombre, tipo=tipo, estado=estado, proveedor_id=proveedor_id)
            db.session.add(r)
            flash(f'Recurso "{nombre}" creado con éxito.', 'success')
        else:
            # Actualizar
            recurso.nombre = nombre
            recurso.tipo = tipo
            recurso.estado = estado
            recurso.proveedor_id = proveedor_id
            flash(f'Recurso "{nombre}" actualizado con éxito.', 'success')

        db.session.commit()
        return redirect(url_for('admin.crud_recursos'))
        
    return render_template('admin/recurso_form.html', recurso=recurso, proveedores=proveedores)

@admin_bp.route('/recursos/delete/<int:id>', methods=['POST'])
@login_required
@admin_required
def eliminar_recurso(id):
    recurso = Recurso.query.get_or_404(id)
    db.session.delete(recurso)
    db.session.commit()
    flash(f'Recurso "{recurso.nombre}" eliminado permanentemente.', 'warning')
    return redirect(url_for('admin.crud_recursos'))


# ==========================================================
#                    CRUD COMENTARIOS (Admin)
# ==========================================================

@admin_bp.route('/comentarios', methods=['GET'])
@login_required
@admin_required
def crud_comentarios():
    # Obtener todos los comentarios, ordenados por fecha descendente
    comentarios = Comentario.query.order_by(Comentario.fecha_creacion.desc()).all()
    return render_template('admin/comentarios_crud.html', comentarios=comentarios)

@admin_bp.route('/comentarios/delete/<int:id>', methods=['POST'])
@login_required
@admin_required
def eliminar_comentario(id):
    comentario = Comentario.query.get_or_404(id)
    db.session.delete(comentario)
    db.session.commit()
    flash('Comentario eliminado por el administrador.', 'warning')
    return redirect(url_for('admin.crud_comentarios'))

# ==========================================================
#                    MODULO REPORTES PDF
# ==========================================================


@admin_bp.route('/reportes/ventas')
@login_required
@admin_required
def reporte_ventas_html():
    # Obtiene todas las reservas pagadas/confirmadas
    ventas = Reserva.query.filter_by(estado_pago='PAGADO').all()
    total_ventas = db.session.query(func.sum(Reserva.monto_total)).filter(Reserva.estado_pago == 'PAGADO').scalar() or 0
    # Usa la NUEVA plantilla para la web
    return render_template('admin/reporte_ventas_web.html', ventas=ventas, total_ventas=total_ventas)

@admin_bp.route('/reportes/ventas/pdf')
@login_required
@admin_required
def reporte_ventas_pdf():
    # 1. Obtiene los datos (sin cambios)
    ventas = Reserva.query.filter_by(estado_pago='PAGADO').all()
    total_ventas = db.session.query(func.sum(Reserva.monto_total)).filter(Reserva.estado_pago == 'PAGADO').scalar() or 0
    
    # 2. Renderiza la plantilla base Pura (sin base.html)
    html_out = render_template('admin/reporte_ventas_base.html', ventas=ventas, total_ventas=total_ventas, is_pdf=True)
    
    # 3. Convierte HTML a PDF usando WeasyPrint (sin cambios)
    pdf = HTML(string=html_out).write_pdf()
    
    # ... (Resto de la función de respuesta PDF) ...
    
    # 4. Crea la respuesta para descarga
    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'attachment; filename=reporte_ventas.pdf'
    return response