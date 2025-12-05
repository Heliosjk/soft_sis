from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import Usuario, db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = Usuario.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('servicios.listar_servicios'))
        else:
            flash('Credenciales incorrectas')
            
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Crear usuario (hasheando password)
        hashed_pw = generate_password_hash(password, method='sha256')
        nuevo_user = Usuario(nombre=nombre, email=email, password=hashed_pw, rol='cliente')
        
        db.session.add(nuevo_user)
        db.session.commit()
        flash('Cuenta creada. Por favor inicia sesión.')
        return redirect(url_for('auth.login'))
        
    return render_template('register.html') # Necesitarás crear este html similar al login

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión exitosamente.', 'info')
    return redirect(url_for('auth.login'))