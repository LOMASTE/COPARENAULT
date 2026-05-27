from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Deporte
from forms import DeporteForm

deportes_bp = Blueprint('deportes', __name__, url_prefix='/deportes')


@deportes_bp.route('/')
@login_required
def listar():
    deportes = Deporte.query.all()
    return render_template('deportes/listar.html', deportes=deportes)


@deportes_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = DeporteForm()
    if form.validate_on_submit():
        deporte = Deporte(nombre=form.nombre.data)
        db.session.add(deporte)
        db.session.commit()
        flash('Deporte creado exitosamente.', 'success')
        return redirect(url_for('deportes.listar'))
    return render_template('deportes/crear.html', form=form, editando=False)


@deportes_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    deporte = db.session.get(Deporte, id)
    if not deporte:
        flash('Deporte no encontrado.', 'danger')
        return redirect(url_for('deportes.listar'))
    form = DeporteForm(obj=deporte)
    if form.validate_on_submit():
        deporte.nombre = form.nombre.data
        db.session.commit()
        flash('Deporte actualizado exitosamente.', 'success')
        return redirect(url_for('deportes.listar'))
    return render_template('deportes/crear.html', form=form, editando=True, deporte=deporte)


@deportes_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    deporte = db.session.get(Deporte, id)
    if deporte:
        db.session.delete(deporte)
        db.session.commit()
        flash('Deporte eliminado.', 'success')
    return redirect(url_for('deportes.listar'))
