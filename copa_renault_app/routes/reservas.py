from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Reserva, DetalleReserva, Producto
from forms import ReservaForm

reservas_bp = Blueprint('reservas', __name__, url_prefix='/reservas')


@reservas_bp.route('/')
@login_required
def listar():
    if current_user.rol == 'usuario':
        reservas = Reserva.query.filter_by(usuario_id=current_user.id).all()
    else:
        reservas = Reserva.query.all()
    return render_template('reservas/listar.html', reservas=reservas)


@reservas_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = ReservaForm()
    form.producto_id.choices = [(p.id, f'{p.nombre} - ${p.precio}') for p in Producto.query.all()]
    if form.validate_on_submit():
        reserva = Reserva(usuario_id=current_user.id, estado='pendiente')
        db.session.add(reserva)
        db.session.flush()
        detalle = DetalleReserva(
            reserva_id=reserva.id,
            producto_id=form.producto_id.data,
            cantidad=form.cantidad.data
        )
        db.session.add(detalle)
        db.session.commit()
        flash('Reserva creada exitosamente.', 'success')
        return redirect(url_for('reservas.listar'))
    return render_template('reservas/crear.html', form=form)


@reservas_bp.route('/cancelar/<int:id>')
@login_required
def cancelar(id):
    reserva = db.session.get(Reserva, id)
    if reserva and (current_user.rol == 'admin' or reserva.usuario_id == current_user.id):
        reserva.estado = 'cancelada'
        db.session.commit()
        flash('Reserva cancelada.', 'success')
    return redirect(url_for('reservas.listar'))
