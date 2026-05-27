from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from models import db, Sponsor
from forms import SponsorForm

sponsors_bp = Blueprint('sponsors', __name__, url_prefix='/sponsors')


@sponsors_bp.route('/')
@login_required
def listar():
    sponsors = Sponsor.query.all()
    return render_template('sponsors/listar.html', sponsors=sponsors)


@sponsors_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    form = SponsorForm()
    if form.validate_on_submit():
        sponsor = Sponsor(
            nombre=form.nombre.data,
            descripcion=form.descripcion.data,
            logo_url=form.logo_url.data
        )
        db.session.add(sponsor)
        db.session.commit()
        flash('Sponsor creado exitosamente.', 'success')
        return redirect(url_for('sponsors.listar'))
    return render_template('sponsors/crear.html', form=form, editando=False)


@sponsors_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    sponsor = db.session.get(Sponsor, id)
    if not sponsor:
        flash('Sponsor no encontrado.', 'danger')
        return redirect(url_for('sponsors.listar'))
    form = SponsorForm(obj=sponsor)
    if form.validate_on_submit():
        sponsor.nombre = form.nombre.data
        sponsor.descripcion = form.descripcion.data
        sponsor.logo_url = form.logo_url.data
        db.session.commit()
        flash('Sponsor actualizado exitosamente.', 'success')
        return redirect(url_for('sponsors.listar'))
    return render_template('sponsors/crear.html', form=form, editando=True, sponsor=sponsor)


@sponsors_bp.route('/eliminar/<int:id>')
@login_required
def eliminar(id):
    sponsor = db.session.get(Sponsor, id)
    if sponsor:
        db.session.delete(sponsor)
        db.session.commit()
        flash('Sponsor eliminado.', 'success')
    return redirect(url_for('sponsors.listar'))
