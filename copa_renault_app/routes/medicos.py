from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Medico
from forms import MedicoForm

medicos_bp = Blueprint('medicos', __name__, url_prefix='/medicos')


@medicos_bp.route('/')
@login_required
def listar():
    medicos = Medico.query.all()
    return render_template('medicos/listar.html', medicos=medicos)


@medicos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = MedicoForm()
    if form.validate_on_submit():
        medico = Medico(
            nombre=form.nombre.data,
            apellido=form.apellido.data,
            telefono=form.telefono.data,
            especialidad=form.especialidad.data
        )
        db.session.add(medico)
        db.session.commit()
        flash('Médico creado exitosamente.', 'success')
        return redirect(url_for('medicos.listar'))
    return render_template('medicos/crear.html', form=form, editando=False)


@medicos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    medico = db.session.get(Medico, id)
    if not medico:
        flash('Médico no encontrado.', 'danger')
        return redirect(url_for('medicos.listar'))
    form = MedicoForm(obj=medico)
    if form.validate_on_submit():
        medico.nombre = form.nombre.data
        medico.apellido = form.apellido.data
        medico.telefono = form.telefono.data
        medico.especialidad = form.especialidad.data
        db.session.commit()
        flash('Médico actualizado exitosamente.', 'success')
        return redirect(url_for('medicos.listar'))
    return render_template('medicos/crear.html', form=form, editando=True, medico=medico)


@medicos_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    medico = db.session.get(Medico, id)
    if medico:
        db.session.delete(medico)
        db.session.commit()
        flash('Médico eliminado.', 'success')
    return redirect(url_for('medicos.listar'))
