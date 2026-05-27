from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Pago, Equipo, Reserva
from forms import PagoForm

pagos_bp = Blueprint('pagos', __name__, url_prefix='/pagos')


@pagos_bp.route('/')
@login_required
def listar():
    pagos = Pago.query.all()
    return render_template('pagos/listar.html', pagos=pagos)


@pagos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = PagoForm()
    form.equipo_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        pago = Pago(
            equipo_id=form.equipo_id.data,
            monto=form.monto.data,
            metodo=form.metodo.data,
            estado=form.estado.data,
            referencia_pago=form.referencia_pago.data
        )
        db.session.add(pago)
        db.session.commit()
        flash('Pago registrado exitosamente.', 'success')
        return redirect(url_for('pagos.listar'))
    return render_template('pagos/crear.html', form=form, editando=False)


@pagos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    pago = db.session.get(Pago, id)
    if not pago:
        flash('Pago no encontrado.', 'danger')
        return redirect(url_for('pagos.listar'))
    form = PagoForm(obj=pago)
    form.equipo_id.choices = [(e.id, e.nombre) for e in Equipo.query.all()]
    if form.validate_on_submit():
        pago.equipo_id = form.equipo_id.data
        pago.monto = form.monto.data
        pago.metodo = form.metodo.data
        pago.estado = form.estado.data
        pago.referencia_pago = form.referencia_pago.data
        db.session.commit()
        flash('Pago actualizado exitosamente.', 'success')
        return redirect(url_for('pagos.listar'))
    return render_template('pagos/crear.html', form=form, editando=True, pago=pago)


@pagos_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    pago = db.session.get(Pago, id)
    if pago:
        db.session.delete(pago)
        db.session.commit()
        flash('Pago eliminado.', 'success')
    return redirect(url_for('pagos.listar'))
