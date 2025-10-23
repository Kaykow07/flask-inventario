from flask import Blueprint, render_template, request, url_for, redirect, flash
from flask_login import login_required
from aplicacion import db
from aplicacion.modelos import Categoria 

inventario = Blueprint('inventario', __name__)

# ========================================================
# RUTA 1: Vista General (Dashboard de Inventario)
# ========================================================
@inventario.route('/')
@login_required
def dashboard():
    # En un futuro, mostraremos productos y estadísticas aquí.
    # Por ahora, solo es la vista base.
    categorias = Categoria.query.all()
    
    return render_template(
        'inventario/dashboard.html', 
        titulo='Dashboard de Inventario',
        categorias=categorias
    )
    
# ========================================================
# RUTA 2: CRUD Básico para Categorías
# ========================================================

@inventario.route('/categorias', methods=['GET', 'POST'])
@login_required
def gestionar_categorias():
    if request.method == 'POST':
        # Lógica para agregar una nueva categoría
        nombre = request.form.get('nombre')
        if nombre:
            nueva_categoria = Categoria(nombre=nombre.strip())
            db.session.add(nueva_categoria)
            db.session.commit()
            flash(f'Categoría "{nombre.strip()}" agregada con éxito.', 'success')
            return redirect(url_for('inventario.gestionar_categorias'))
        else:
            flash('El nombre de la categoría no puede estar vacío.', 'danger')
            
    # Muestra la lista de categorías existentes
    categorias = Categoria.query.order_by(Categoria.nombre).all()
    return render_template(
        'inventario/categorias.html', 
        titulo='Gestión de Categorías', 
        categorias=categorias
    )