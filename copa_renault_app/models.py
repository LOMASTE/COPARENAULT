from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()


class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(255), nullable=False)

    reservas = db.relationship('Reserva', backref='usuario', lazy=True)


class Deporte(db.Model):
    __tablename__ = 'deportes'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255), nullable=False)

    equipos = db.relationship('Equipo', backref='deporte', lazy=True)


class Equipo(db.Model):
    __tablename__ = 'equipos'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255), nullable=False)
    colegio = db.Column(db.String(255))
    deporte_id = db.Column(db.Integer, db.ForeignKey('deportes.id'))
    cantidad_jugadores = db.Column(db.Integer)

    jugadores = db.relationship('Jugador', backref='equipo', lazy=True)
    pagos = db.relationship('Pago', backref='equipo', lazy=True)
    inscripciones = db.relationship('Inscripcion', backref='equipo', lazy=True)
    asistencias_medicas = db.relationship('AsistenciaMedica', backref='equipo', lazy=True)


class Jugador(db.Model):
    __tablename__ = 'jugadores'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255), nullable=False)
    apellido = db.Column(db.String(255), nullable=False)
    dni = db.Column(db.String(255), unique=True, nullable=False)
    numero_camiseta = db.Column(db.Integer)
    posicion = db.Column(db.String(255))
    equipo_id = db.Column(db.Integer, db.ForeignKey('equipos.id'), nullable=False)

    asistencias_medicas = db.relationship('AsistenciaMedica', backref='jugador', lazy=True)


class Partido(db.Model):
    __tablename__ = 'partidos'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equipo1_id = db.Column(db.Integer, db.ForeignKey('equipos.id'), nullable=False)
    equipo2_id = db.Column(db.Integer, db.ForeignKey('equipos.id'), nullable=False)
    fecha = db.Column(db.Date)
    hora = db.Column(db.Time)
    goles_equipo1 = db.Column(db.Integer, default=0)
    goles_equipo2 = db.Column(db.Integer, default=0)
    estado = db.Column(db.String(255), default='programado')

    equipo1 = db.relationship('Equipo', foreign_keys=[equipo1_id])
    equipo2 = db.relationship('Equipo', foreign_keys=[equipo2_id])


class Producto(db.Model):
    __tablename__ = 'productos'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255))
    precio = db.Column(db.Numeric(10, 2))
    descripcion = db.Column(db.Text)

    restricciones = db.relationship('Restriccion', secondary='producto_restriccion', lazy='subquery',
                                    backref=db.backref('productos', lazy=True))
    detalles = db.relationship('DetalleReserva', backref='producto', lazy=True)


class Restriccion(db.Model):
    __tablename__ = 'restricciones'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255))


class ProductoRestriccion(db.Model):
    __tablename__ = 'producto_restriccion'
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), primary_key=True)
    restriccion_id = db.Column(db.Integer, db.ForeignKey('restricciones.id'), primary_key=True)


class Reserva(db.Model):
    __tablename__ = 'reservas'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    estado = db.Column(db.String(255), default='pendiente')

    detalles = db.relationship('DetalleReserva', backref='reserva', lazy=True)
    pagos = db.relationship('Pago', backref='reserva', lazy=True)


class DetalleReserva(db.Model):
    __tablename__ = 'detalle_reserva'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    reserva_id = db.Column(db.Integer, db.ForeignKey('reservas.id'))
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'))
    cantidad = db.Column(db.Integer)


class Pago(db.Model):
    __tablename__ = 'pagos'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey('equipos.id'))
    reserva_id = db.Column(db.Integer, db.ForeignKey('reservas.id'))
    monto = db.Column(db.Numeric(10, 2))
    metodo = db.Column(db.String(255))
    estado = db.Column(db.String(255), default='pendiente')
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    referencia_pago = db.Column(db.String(255))


class Sponsor(db.Model):
    __tablename__ = 'sponsors'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255))
    descripcion = db.Column(db.Text)
    logo_url = db.Column(db.String(255))


class Inscripcion(db.Model):
    __tablename__ = 'inscripciones'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey('equipos.id'))
    fecha_inscripcion = db.Column(db.Date, default=datetime.utcnow)
    estado = db.Column(db.String(255), default='pendiente')
    pago_id = db.Column(db.Integer, db.ForeignKey('pagos.id'))


class Medico(db.Model):
    __tablename__ = 'medicos'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255))
    apellido = db.Column(db.String(255))
    telefono = db.Column(db.String(255))
    especialidad = db.Column(db.String(255))

    asistencias = db.relationship('AsistenciaMedica', backref='medico', lazy=True)


class AsistenciaMedica(db.Model):
    __tablename__ = 'asistencias_medicas'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    medico_id = db.Column(db.Integer, db.ForeignKey('medicos.id'))
    jugador_id = db.Column(db.Integer, db.ForeignKey('jugadores.id'))
    equipo_id = db.Column(db.Integer, db.ForeignKey('equipos.id'))
    descripcion = db.Column(db.Text)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
