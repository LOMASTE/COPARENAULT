from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, AsistenciaMedica, Medico, Jugador, Equipo
from forms import AsistenciaMedicaForm

asistencias_bp = Blueprint('asistencias', __name__, url_prefix='/asistencias')


@asistencias_bp.route('/')
@login_required
def listar():
    asistencias = AsistenciaMedica.query.all()
    return render_template('asistencias/listar.html', asistencias=asistencias)


@asistencias_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = AsistenciaMedicaForm()
    form.medico_id.choices = [(m.id, f'{m.nombre} {m.apellido}') for m in Medico.query.all()]
    form.jugador_id.choices = [(j.id, f'{j.nombre} {j.apellido}') for j in Jugador.query.all()]
    form.equipo_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        asistencia = AsistenciaMedica(
            medico_id=form.medico_id.data,
            jugador_id=form.jugador_id.data,
            equipo_id=form.equipo_id.data,
            descripcion=form.descripcion.data,
            fecha=form.fecha.data
        )
        db.session.add(asistencia)
        db.session.commit()
        flash('Asistencia médica registrada exitosamente.', 'success')
        return redirect(url_for('asistencias.listar'))
    return render_template('asistencias/crear.html', form=form, editando=False)


@asistencias_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    asistencia = db.session.get(AsistenciaMedica, id)
    if asistencia:
        db.session.delete(asistencia)
        db.session.commit()
        flash('Asistencia médica eliminada.', 'success')
    return redirect(url_for('asistencias.listar'))
