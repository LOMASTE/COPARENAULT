import os
from flask import Flask, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from models import db, Usuario
from forms import LoginForm, RegisterForm

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.login_message = 'Por favor inicia sesión para acceder a esta página.'


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Usuario, int(user_id))


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from routes.equipos import equipos_bp
    from routes.jugadores import jugadores_bp
    from routes.partidos import partidos_bp
    from routes.productos import productos_bp
    from routes.reservas import reservas_bp
    from routes.sponsors import sponsors_bp
    from routes.inscripciones import inscripciones_bp
    from routes.pagos import pagos_bp
    from routes.medicos import medicos_bp
    from routes.asistencias import asistencias_bp
    from routes.deportes import deportes_bp

    app.register_blueprint(equipos_bp)
    app.register_blueprint(jugadores_bp)
    app.register_blueprint(partidos_bp)
    app.register_blueprint(productos_bp)
    app.register_blueprint(reservas_bp)
    app.register_blueprint(sponsors_bp)
    app.register_blueprint(inscripciones_bp)
    app.register_blueprint(pagos_bp)
    app.register_blueprint(medicos_bp)
    app.register_blueprint(asistencias_bp)
    app.register_blueprint(deportes_bp)

    with app.app_context():
        db.create_all()
        if not Usuario.query.filter_by(email='admin@coparenault.com').first():
            admin = Usuario(
                username='admin',
                email='admin@coparenault.com',
                password=generate_password_hash('admin123'),
                rol='admin'
            )
            db.session.add(admin)
            db.session.commit()

    @app.route('/')
    def index():
        from models import Partido, Equipo, Jugador, Sponsor, Producto
        from datetime import datetime
        proximos_partidos = Partido.query.filter(
            Partido.estado.in_(['programado', 'en_curso'])
        ).order_by(Partido.fecha.asc()).limit(4).all()
        noticias = [
            {'titulo': 'Comienza la Copa Renault 2026', 'resumen': 'El torneo más esperado del año ya tiene fecha de inicio. Inscripciones abiertas hasta el 15 de junio.', 'fecha': '26/05/2026'},
            {'titulo': 'Nuevos sponsors confirmados', 'resumen': 'Importantes marcas se suman como sponsors oficiales de la Copa Renault 2026.', 'fecha': '20/05/2026'},
            {'titulo': 'Reglamento actualizado', 'resumen': 'Se han actualizado las normas del torneo. Revisá el nuevo reglamento en la sección de documentos.', 'fecha': '15/05/2026'},
        ]
        stats = {
            'equipos': Equipo.query.count(),
            'jugadores': Jugador.query.count(),
            'partidos': Partido.query.count(),
            'sponsors': Sponsor.query.count(),
            'productos': Producto.query.count(),
        }
        return render_template('index.html', proximos_partidos=proximos_partidos, noticias=noticias, stats=stats, now=datetime.now())

    @app.route('/dashboard')
    @login_required
    def dashboard():
        from models import Equipo, Jugador, Partido, Sponsor, Producto
        stats = {
            'equipos': Equipo.query.count(),
            'jugadores': Jugador.query.count(),
            'partidos': Partido.query.count(),
            'sponsors': Sponsor.query.count(),
            'productos': Producto.query.count(),
        }
        return render_template('dashboard.html', stats=stats)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        form = LoginForm()
        if form.validate_on_submit():
            user = Usuario.query.filter_by(email=form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                next_page = request.args.get('next')
                flash(f'Bienvenido {user.username}!', 'success')
                return redirect(next_page or url_for('dashboard'))
            flash('Email o contraseña incorrectos.', 'danger')
        return render_template('auth/login.html', form=form)

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        form = RegisterForm()
        if form.validate_on_submit():
            if Usuario.query.filter_by(email=form.email.data).first():
                flash('El email ya está registrado.', 'danger')
                return render_template('auth/register.html', form=form)
            user = Usuario(
                username=form.username.data,
                email=form.email.data,
                password=generate_password_hash(form.password.data),
                rol=form.rol.data
            )
            db.session.add(user)
            db.session.commit()
            flash('Registro exitoso. Ahora puedes iniciar sesión.', 'success')
            return redirect(url_for('login'))
        return render_template('auth/register.html', form=form)

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('Has cerrado sesión.', 'info')
        return redirect(url_for('index'))

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
