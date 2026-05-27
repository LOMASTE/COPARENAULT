from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Inscripcion, Equipo, Pago
from forms import InscripcionForm

inscripciones_bp = Blueprint('inscripciones', __name__, url_prefix='/inscripciones')


@inscripciones_bp.route('/')
@login_required
def listar():
    inscripciones = Inscripcion.query.all()
    return render_template('inscripciones/listar.html', inscripciones=inscripciones)


@inscripciones_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = InscripcionForm()
    form.equipo_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        inscripcion = Inscripcion(
            equipo_id=form.equipo_id.data,
            estado=form.estado.data
        )
        db.session.add(inscripcion)
        db.session.commit()
        flash('Inscripción creada exitosamente.', 'success')
        return redirect(url_for('inscripciones.listar'))
    return render_template('inscripciones/crear.html', form=form, editando=False)


@inscripciones_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    inscripcion = db.session.get(Inscripcion, id)
    if not inscripcion:
        flash('Inscripción no encontrada.', 'danger')
        return redirect(url_for('inscripciones.listar'))
    form = InscripcionForm(obj=inscripcion)
    form.equipo_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        inscripcion.estado = form.estado.data
        db.session.commit()
        flash('Inscripción actualizada exitosamente.', 'success')
        return redirect(url_for('inscripciones.listar'))
    return render_template('inscripciones/crear.html', form=form, editando=True, inscripcion=inscripcion)


@inscripciones_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    inscripcion = db.session.get(Inscripcion, id)
    if inscripcion:
        db.session.delete(inscripcion)
        db.session.commit()
        flash('Inscripción eliminada.', 'success')
    return redirect(url_for('inscripciones.listar'))
