from app import create_app
from models import db, Deporte, Equipo, Jugador, Medico, Sponsor, Producto, Restriccion, Usuario
from werkzeug.security import generate_password_hash
from datetime import date

app = create_app()

with app.app_context():
    db.create_all()

    if Deporte.query.first():
        print("La base de datos ya tiene datos. Omitiendo seed.")
        exit()

    deportes = ['Fútbol', 'Básquet', 'Vóley', 'Handball', 'Tenis']
    for d in deportes:
        db.session.add(Deporte(nombre=d))

    equipos_data = [
        ('Los Tigres', 'Colegio San Martín', 1, 15),
        ('Águilas Doradas', 'Colegio Belgrano', 1, 14),
        ('Leones FC', 'Colegio Rivadavia', 2, 12),
        ('Halcones', 'Colegio Güemes', 2, 10),
        ('Cóndores', 'Colegio Sarmiento', 3, 12),
        ('Panteras', 'Colegio Moreno', 3, 10),
    ]
    for nom, col, dep_id, cant in equipos_data:
        db.session.add(Equipo(nombre=nom, colegio=col, deporte_id=dep_id, cantidad_jugadores=cant))
    db.session.flush()

    equipos = Equipo.query.all()
    jugadores_data = [
        ('Juan', 'Pérez', '12345678', 10, 'Delantero', equipos[0].id),
        ('Carlos', 'García', '23456789', 7, 'Mediocampista', equipos[0].id),
        ('Luis', 'Rodríguez', '34567890', 1, 'Arquero', equipos[0].id),
        ('Pedro', 'López', '45678901', 9, 'Delantero', equipos[1].id),
        ('Martín', 'González', '56789012', 5, 'Defensor', equipos[1].id),
        ('Jorge', 'Martínez', '67890123', 8, 'Mediocampista', equipos[2].id),
        ('Andrés', 'Fernández', '78901234', 11, 'Delantero', equipos[3].id),
        ('Diego', 'Ramírez', '89012345', 4, 'Defensor', equipos[4].id),
        ('Facundo', 'Torres', '90123456', 6, 'Mediocampista', equipos[5].id),
        ('Santiago', 'Díaz', '01234567', 3, 'Defensor', equipos[5].id),
    ]
    for nom, ape, dni, num, pos, eq_id in jugadores_data:
        db.session.add(Jugador(nombre=nom, apellido=ape, dni=dni, numero_camiseta=num, posicion=pos, equipo_id=eq_id))

    medicos_data = [
        ('Dr. Roberto', 'Álvarez', '+54 11 5555-0101', 'Traumatología'),
        ('Dra. María', 'Luna', '+54 11 5555-0202', 'Medicina Deportiva'),
        ('Dr. Pablo', 'Costa', '+54 11 5555-0303', 'Cardiología'),
    ]
    for nom, ape, tel, esp in medicos_data:
        db.session.add(Medico(nombre=nom, apellido=ape, telefono=tel, especialidad=esp))

    sponsors_data = [
        ('Renault Argentina', 'Patrocinador oficial del torneo', 'https://www.renault.com.ar/favicon.ico'),
        ('Gatorade', 'Hidratación oficial', None),
        ('Nike', 'Indumentaria deportiva', None),
    ]
    for nom, desc, logo in sponsors_data:
        db.session.add(Sponsor(nombre=nom, descripcion=desc, logo_url=logo))

    productos_data = [
        ('Agua mineral', 150.00, 'Agua sin gas 500ml'),
        ('Gatorade', 250.00, 'Bebida hidratante 500ml'),
        ('Barrita de cereal', 200.00, 'Barrita energética de chocolate'),
        ('Sándwich de miga', 350.00, 'Sándwich de jamón y queso'),
        ('Fruta fresca', 180.00, 'Manzana o banana'),
    ]
    for nom, prec, desc in productos_data:
        db.session.add(Producto(nombre=nom, precio=prec, descripcion=desc))

    restricciones_data = ['Sin TACC', 'Vegano', 'Sin lactosa', 'Vegetariano']
    for r in restricciones_data:
        db.session.add(Restriccion(nombre=r))

    if not Usuario.query.filter_by(email='organizador@coparenault.com').first():
        db.session.add(Usuario(
            username='organizador',
            email='organizador@coparenault.com',
            password=generate_password_hash('organizador123'),
            rol='organizador'
        ))

    db.session.commit()
    print("Seed completado exitosamente!")
    print("Usuarios creados:")
    print("  admin - admin@coparenault.com / admin123")
    print("  organizador - organizador@coparenault.com / organizador123")
