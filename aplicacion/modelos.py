from aplicacion import db, login_manager
from flask_login import UserMixin
from datetime import datetime
from sqlalchemy.orm import relationship 


@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

class Usuario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    
    # Relación 1:N: Un usuario puede hacer muchos movimientos de inventario
    movimientos = db.relationship('Movimiento', backref='autor_movimiento', lazy=True)

    def __repr__(self):
        return f"Usuario('{self.username}', '{self.email}')"

# =======================================================
# MODELO 1: CATEGORIA
# Define grupos para organizar los productos (ej: Electrónica, Oficina)
# =======================================================

class Categoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    
    # Relación 1:N: Una categoría tiene muchos productos
    productos = db.relationship('Producto', backref='categoria', lazy=True)

    def __repr__(self):
        return f"Categoria('{self.nombre}')"

# =======================================================
# MODELO 2: PRODUCTO (El centro del inventario)
# =======================================================

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    sku = db.Column(db.String(50), unique=True, nullable=False) # Código de producto único
    stock_actual = db.Column(db.Integer, nullable=False, default=0)
    precio_unitario = db.Column(db.Float, nullable=False, default=0.0)
    
    # Columna para la relación 1:N (llave foránea)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'), nullable=False)
    
    # Relación 1:N: Un producto tiene muchos movimientos (entradas/salidas)
    movimientos = db.relationship('Movimiento', backref='producto', lazy=True)

    def __repr__(self):
        return f"Producto('{self.nombre}', Stock: {self.stock_actual})"

# =======================================================
# MODELO 3: MOVIMIENTO (La lógica del inventario)
# Registra cada entrada o salida de stock
# =======================================================

class Movimiento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    
    # Tipo de movimiento: 'ENTRADA' (compra) o 'SALIDA' (venta/uso)
    tipo = db.Column(db.String(10), nullable=False) 
    
    cantidad = db.Column(db.Integer, nullable=False)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Llaves foráneas
    producto_id = db.Column(db.Integer, db.ForeignKey('producto.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

    def __repr__(self):
        return f"Movimiento('{self.tipo}' de {self.cantidad} unidades, Producto ID: {self.producto_id})"