from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Equipo, Deporte
from forms import EquipoForm

equipos_bp = Blueprint('equipos', __name__, url_prefix='/equipos')


@equipos_bp.route('/')
@login_required
def listar():
    equipos = Equipo.query.all()
    return render_template('equipos/listar.html', equipos=equipos)


@equipos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = EquipoForm()
    form.deporte_id.choices = [(d.id, d.nombre) for d in Deporte.query.all()]
    if form.validate_on_submit():
        equipo = Equipo(
            nombre=form.nombre.data,
            colegio=form.colegio.data,
            deporte_id=form.deporte_id.data,
            cantidad_jugadores=form.cantidad_jugadores.data
        )
        db.session.add(equipo)
        db.session.commit()
        flash('Equipo creado exitosamente.', 'success')
        return redirect(url_for('equipos.listar'))
    return render_template('equipos/crear.html', form=form, editando=False)


@equipos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    equipo = db.session.get(Equipo, id)
    if not equipo:
        flash('Equipo no encontrado.', 'danger')
        return redirect(url_for('equipos.listar'))
    form = EquipoForm(obj=equipo)
    form.deporte_id.choices = [(d.id, d.nombre) for d in Deporte.query.all()]
    if form.validate_on_submit():
        equipo.nombre = form.nombre.data
        equipo.colegio = form.colegio.data
        equipo.deporte_id = form.deporte_id.data
        equipo.cantidad_jugadores = form.cantidad_jugadores.data
        db.session.commit()
        flash('Equipo actualizado exitosamente.', 'success')
        return redirect(url_for('equipos.listar'))
    return render_template('equipos/crear.html', form=form, editando=True, equipo=equipo)


@equipos_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    equipo = db.session.get(Equipo, id)
    if equipo:
        db.session.delete(equipo)
        db.session.commit()
        flash('Equipo eliminado.', 'success')
    return redirect(url_for('equipos.listar'))
