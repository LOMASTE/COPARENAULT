from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Producto
from forms import ProductoForm

productos_bp = Blueprint('productos', __name__, url_prefix='/productos')


@productos_bp.route('/')
@login_required
def listar():
    productos = Producto.query.all()
    return render_template('productos/listar.html', productos=productos)


@productos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = ProductoForm()
    if form.validate_on_submit():
        producto = Producto(
            nombre=form.nombre.data,
            precio=form.precio.data,
            descripcion=form.descripcion.data
        )
        db.session.add(producto)
        db.session.commit()
        flash('Producto creado exitosamente.', 'success')
        return redirect(url_for('productos.listar'))
    return render_template('productos/crear.html', form=form, editando=False)


@productos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    producto = db.session.get(Producto, id)
    if not producto:
        flash('Producto no encontrado.', 'danger')
        return redirect(url_for('productos.listar'))
    form = ProductoForm(obj=producto)
    if form.validate_on_submit():
        producto.nombre = form.nombre.data
        producto.precio = form.precio.data
        producto.descripcion = form.descripcion.data
        db.session.commit()
        flash('Producto actualizado exitosamente.', 'success')
        return redirect(url_for('productos.listar'))
    return render_template('productos/crear.html', form=form, editando=True, producto=producto)


@productos_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    producto = db.session.get(Producto, id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
        flash('Producto eliminado.', 'success')
    return redirect(url_for('productos.listar'))
