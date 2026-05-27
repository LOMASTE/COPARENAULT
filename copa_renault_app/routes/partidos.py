from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Partido, Equipo
from forms import PartidoForm

partidos_bp = Blueprint('partidos', __name__, url_prefix='/partidos')


@partidos_bp.route('/')
@login_required
def listar():
    partidos = Partido.query.all()
    return render_template('partidos/listar.html', partidos=partidos)


@partidos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = PartidoForm()
    form.equipo1_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    form.equipo2_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        if form.equipo1_id.data == form.equipo2_id.data:
            flash('Los equipos deben ser diferentes.', 'danger')
            return render_template('partidos/crear.html', form=form, editando=False)
        partido = Partido(
            equipo1_id=form.equipo1_id.data,
            equipo2_id=form.equipo2_id.data,
            fecha=form.fecha.data,
            hora=form.hora.data,
            goles_equipo1=form.goles_equipo1.data,
            goles_equipo2=form.goles_equipo2.data,
            estado=form.estado.data
        )
        db.session.add(partido)
        db.session.commit()
        flash('Partido creado exitosamente.', 'success')
        return redirect(url_for('partidos.listar'))
    return render_template('partidos/crear.html', form=form, editando=False)


@partidos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    partido = db.session.get(Partido, id)
    if not partido:
        flash('Partido no encontrado.', 'danger')
        return redirect(url_for('partidos.listar'))
    form = PartidoForm(obj=partido)
    form.equipo1_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    form.equipo2_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        partido.equipo1_id = form.equipo1_id.data
        partido.equipo2_id = form.equipo2_id.data
        partido.fecha = form.fecha.data
        partido.hora = form.hora.data
        partido.goles_equipo1 = form.goles_equipo1.data
        partido.goles_equipo2 = form.goles_equipo2.data
        partido.estado = form.estado.data
        db.session.commit()
        flash('Partido actualizado exitosamente.', 'success')
        return redirect(url_for('partidos.listar'))
    return render_template('partidos/crear.html', form=form, editando=True, partido=partido)


@partidos_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    partido = db.session.get(Partido, id)
    if partido:
        db.session.delete(partido)
        db.session.commit()
        flash('Partido eliminado.', 'success')
    return redirect(url_for('partidos.listar'))
