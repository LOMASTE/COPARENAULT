from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Jugador, Equipo
from forms import JugadorForm

jugadores_bp = Blueprint('jugadores', __name__, url_prefix='/jugadores')


@jugadores_bp.route('/')
@login_required
def listar():
    jugadores = Jugador.query.all()
    return render_template('jugadores/listar.html', jugadores=jugadores)


@jugadores_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = JugadorForm()
    form.equipo_id.choices = [(e.id, f'{e.nombre} - {e.colegio or ""}') for e in Equipo.query.all()]
    if form.validate_on_submit():
        jugador = Jugador(
            nombre=form.nombre.data,
            apellido=form.apellido.data,
            dni=form.dni.data,
            numero_camiseta=form.numero_camiseta.data,
            posicion=form.posicion.data,
            equipo_id=form.equipo_id.data
        )
        db.session.add(jugador)
        db.session.commit()
        flash('Jugador creado exitosamente.', 'success')
        return redirect(url_for('jugadores.listar'))
    return render_template('jugadores/crear.html', form=form, editando=False)


@jugadores_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    jugador = db.session.get(Jugador, id)
    if not jugador:
        flash('Jugador no encontrado.', 'danger')
        return redirect(url_for('jugadores.listar'))
    form = JugadorForm(obj=jugador)
    form.equipo_id.choices = [(e.id, f'{e.nombre} - {e.colegio or ""}') for e in Equipo.query.all()]
    if form.validate_on_submit():
        jugador.nombre = form.nombre.data
        jugador.apellido = form.apellido.data
        jugador.dni = form.dni.data
        jugador.numero_camiseta = form.numero_camiseta.data
        jugador.posicion = form.posicion.data
        jugador.equipo_id = form.equipo_id.data
        db.session.commit()
        flash('Jugador actualizado exitosamente.', 'success')
        return redirect(url_for('jugadores.listar'))
    return render_template('jugadores/crear.html', form=form, editando=True, jugador=jugador)


@jugadores_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    jugador = db.session.get(Jugador, id)
    if jugador:
        db.session.delete(jugador)
        db.session.commit()
        flash('Jugador eliminado.', 'success')
    return redirect(url_for('jugadores.listar'))
