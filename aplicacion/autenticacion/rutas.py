from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, current_user, logout_user, login_required
from aplicacion import db 
from aplicacion.modelos import Usuario 
from aplicacion.autenticacion.formularios import FormularioRegistro, FormularioLogin
from werkzeug.security import generate_password_hash, check_password_hash

autenticacion = Blueprint('autenticacion', __name__)

@autenticacion.route('/registro', methods=['GET', 'POST'])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for('inventario.dashboard'))
    
    form = FormularioRegistro()
    
    if form.validate_on_submit():
        # Hashear la contraseña antes de guardarla
        hashed_password = generate_password_hash(form.password.data)
        
        usuario = Usuario(
            username=form.username.data, 
            email=form.email.data, 
            password=hashed_password
        )
        
        db.session.add(usuario)
        db.session.commit()
        flash(f'Cuenta creada para {form.username.data}! Ya puedes iniciar sesión.', 'success')
        return redirect(url_for('autenticacion.login'))
        
    return render_template('autenticacion/registro.html', titulo='Registro', form=form)


@autenticacion.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('inventario.dashboard'))
    
    form = FormularioLogin()
    
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form.email.data).first()
        
        # Verificar usuario y contraseña hasheada
        if usuario and check_password_hash(usuario.password, form.password.data):
            login_user(usuario)
            flash('¡Inicio de sesión exitoso!', 'success')
            
            # Redirigir al usuario a la página que intentaba acceder (si existe)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('inventario.dashboard'))
        else:
            flash('Inicio de sesión fallido. Por favor revisa el email y la contraseña.', 'danger')
            
    return render_template('autenticacion/login.html', titulo='Iniciar Sesión', form=form)


@autenticacion.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('autenticacion.login'))