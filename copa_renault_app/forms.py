from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, IntegerField, DateField, TimeField, TextAreaField, DecimalField, DateTimeField
from wtforms.validators import DataRequired, Email, Length, Optional


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired()])


class RegisterForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    rol = SelectField('Rol', choices=[
        ('admin', 'Administrador'),
        ('organizador', 'Organizador'),
        ('usuario', 'Usuario')
    ], validators=[DataRequired()])


class EquipoForm(FlaskForm):
    nombre = StringField('Nombre del equipo', validators=[DataRequired()])
    colegio = StringField('Colegio', validators=[Optional()])
    deporte_id = SelectField('Deporte', coerce=int, validators=[DataRequired()])
    cantidad_jugadores = IntegerField('Cantidad de jugadores', validators=[Optional()])


class JugadorForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    apellido = StringField('Apellido', validators=[DataRequired()])
    dni = StringField('DNI', validators=[DataRequired(), Length(min=7, max=15)])
    numero_camiseta = IntegerField('Número de camiseta', validators=[Optional()])
    posicion = StringField('Posición', validators=[Optional()])
    equipo_id = SelectField('Equipo', coerce=int, validators=[DataRequired()])


class PartidoForm(FlaskForm):
    equipo1_id = SelectField('Equipo Local', coerce=int, validators=[DataRequired()])
    equipo2_id = SelectField('Equipo Visitante', coerce=int, validators=[DataRequired()])
    fecha = DateField('Fecha', validators=[Optional()])
    hora = TimeField('Hora', validators=[Optional()])
    goles_equipo1 = IntegerField('Goles Local', validators=[Optional()], default=0)
    goles_equipo2 = IntegerField('Goles Visitante', validators=[Optional()], default=0)
    estado = SelectField('Estado', choices=[
        ('programado', 'Programado'),
        ('en_curso', 'En curso'),
        ('finalizado', 'Finalizado'),
        ('suspendido', 'Suspendido')
    ], validators=[DataRequired()])


class ProductoForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    precio = DecimalField('Precio', validators=[DataRequired()])
    descripcion = TextAreaField('Descripción', validators=[Optional()])


class ReservaForm(FlaskForm):
    producto_id = SelectField('Producto', coerce=int, validators=[DataRequired()])
    cantidad = IntegerField('Cantidad', validators=[DataRequired()])


class SponsorForm(FlaskForm):
    nombre = StringField('Nombre del Sponsor', validators=[DataRequired()])
    descripcion = TextAreaField('Descripción', validators=[Optional()])
    logo_url = StringField('URL del Logo', validators=[Optional()])


class InscripcionForm(FlaskForm):
    equipo_id = SelectField('Equipo', coerce=int, validators=[DataRequired()])
    estado = SelectField('Estado', choices=[
        ('pendiente', 'Pendiente'),
        ('aprobada', 'Aprobada'),
        ('rechazada', 'Rechazada')
    ], validators=[DataRequired()])


class PagoForm(FlaskForm):
    equipo_id = SelectField('Equipo', coerce=int, validators=[Optional()])
    monto = DecimalField('Monto', validators=[DataRequired()])
    metodo = SelectField('Método de pago', choices=[
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
        ('mercadopago', 'Mercado Pago')
    ], validators=[DataRequired()])
    estado = SelectField('Estado', choices=[
        ('pendiente', 'Pendiente'),
        ('completado', 'Completado'),
        ('reembolsado', 'Reembolsado')
    ], validators=[DataRequired()])
    referencia_pago = StringField('Referencia de pago', validators=[Optional()])


class MedicoForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    apellido = StringField('Apellido', validators=[DataRequired()])
    telefono = StringField('Teléfono', validators=[Optional()])
    especialidad = StringField('Especialidad', validators=[Optional()])


class AsistenciaMedicaForm(FlaskForm):
    medico_id = SelectField('Médico', coerce=int, validators=[DataRequired()])
    jugador_id = SelectField('Jugador', coerce=int, validators=[DataRequired()])
    equipo_id = SelectField('Equipo', coerce=int, validators=[DataRequired()])
    descripcion = TextAreaField('Descripción', validators=[DataRequired()])
    fecha = DateTimeField('Fecha', validators=[Optional()])


class DeporteForm(FlaskForm):
    nombre = StringField('Nombre del deporte', validators=[DataRequired()])
