from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# configuracion
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# -------------------------
# TABLA INTERMEDIA (N-M)
# -------------------------
libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

# -------------------------
# MODELOS
# -------------------------

# 1-N (Autor -> Libro)
class Autor(db.Model):
    __tablename__ = "autores"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))

    libros = db.relationship(
        "Libro",
        back_populates="autor",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Autor {self.nombre} ({self.nacionalidad})>"


class Libro(db.Model):
    __tablename__ = "libros"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer)

    # FK (1-N)
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"))
    autor = db.relationship("Autor", back_populates="libros")

    # N-M
    generos = db.relationship(
        "Genero",
        secondary=libro_genero,
        back_populates="libros"
    )

    def __repr__(self):
        return f"<Libro {self.titulo} - Autor: {self.autor.nombre if self.autor else None}>"


class Genero(db.Model):
    __tablename__ = "generos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)

    libros = db.relationship(
        "Libro",
        secondary=libro_genero,
        back_populates="generos"
    )

    def __repr__(self):
        return f"<Genero {self.nombre}>"

# -------------------------
# FUNCIONES
# -------------------------

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada correctamente")


def insertar_datos():
    with app.app_context():

        # autores
        a1 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiano")
        a2 = Autor(nombre="Mario Vargas Llosa", nacionalidad="Peruano")
        a3 = Autor(nombre="Isaac Asimov", nacionalidad="Ruso-Americano")

        # generos
        g1 = Genero(nombre="Ficcion")
        g2 = Genero(nombre="Ciencia")
        g3 = Genero(nombre="Historia")
        g4 = Genero(nombre="Tecnologia")

        # libros
        l1 = Libro(titulo="Cien años de soledad", anio=1967, autor=a1)
        l2 = Libro(titulo="El amor en los tiempos del colera", anio=1985, autor=a1)
        l3 = Libro(titulo="La ciudad y los perros", anio=1963, autor=a2)
        l4 = Libro(titulo="Fundacion", anio=1951, autor=a3)
        l5 = Libro(titulo="Yo robot", anio=1950, autor=a3)

        # relaciones N-M
        l1.generos.extend([g1])
        l2.generos.extend([g1])
        l3.generos.extend([g1, g3])
        l4.generos.extend([g1, g2])
        l5.generos.extend([g2, g4])

        db.session.add_all([a1, a2, a3, g1, g2, g3, g4, l1, l2, l3, l4, l5])
        db.session.commit()

        print("Datos insertados correctamente")


def consultar_datos():
    with app.app_context():

        print("\n📚 AUTORES Y SUS LIBROS")
        autores = Autor.query.all()
        for a in autores:
            print(f"\n{a.nombre}:")
            for l in a.libros:
                print(f" - {l.titulo}")

        print("\n🏷️ GENEROS Y SUS LIBROS")
        generos = Genero.query.all()
        for g in generos:
            print(f"\n{g.nombre}:")
            for l in g.libros:
                print(f" - {l.titulo}")


def actualizar_datos():
    with app.app_context():
        print("\nActualizando libro...")

        libro = Libro.query.filter_by(id=1).first()

        if libro:
            libro.titulo = "Cien años de soledad (Actualizado)"
            db.session.commit()
            print("Libro actualizado")
        else:
            print("Libro no encontrado")


def eliminar_datos():
    with app.app_context():
        print("\nEliminando autor (cascade)...")

        autor = Autor.query.filter_by(id=1).first()

        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("Autor eliminado (y sus libros tambien)")
        else:
            print("Autor no encontrado")


# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    eliminar_datos()
    consultar_datos()