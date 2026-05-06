#relaciones 1-n con orm
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
#configuracion de SQLAlchemy
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
#declaracion para usar SQLAchemy
db=SQLAlchemy(app)
#definicion de modelos
class User(db.Model):
    __tablename__="users"
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(50),nullable=False)
    email=db.Column(db.String(100),nullable=False)
    posts=db.relationship('Post',back_populates="user",cascade="all, delete-orphan")
    def __repr__(self):
        return f"<Usuario(name={self.name},correo:={self.email})"
class Post(db.Model):
    __tablename__="posts"
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=False)
    content=db.Column(db.Text,nullable=False)
    #llaves foraneas
    user_id=db.Column(db.Integer,db.ForeignKey("users.id"))
    user=db.relationship("User",back_populates="posts") 
    def __repr__(self):
        return f"<Post(title={self.title} user_id={self.user.name} email:{self.user.email})>" 
def init_db():
    with app.app_context():
        db.create_all()
        print("base de datos creada satisfactoriamente")
#operaciones crud
def insert_data():
    with app.app_context():
        #crear objetos de tipo ususario
        user1=User(name="Brayan Condori",email="brayan@example.com")
        user2=User(name="Ricardo Tapia",email="ricky@example.com")
        user3=User(name="Zacarias Flores",email="zaca@gmail.com")
        #crear objetos para entradas
        post1=Post(title="Mi primer post de Brayan",content="Este es el contenido de mi primer post",user=user1)
        post2=Post(title="Mi segundo post de Brayan",content="Este es el contenido de mi segundo post",user=user1)
        post3=Post(title="Mi primer post de Ricardo",content="Este es el contenido de mi primer post",user=user2)
        post4=Post(title="Mi primer post de Zacarias",content="Este es el contenido de mi primer post",user=user3)
        db.session.add_all([user1,user2,user3,post1,post2,post3,post4])
        db.session.commit()
        print("usuarios y entradas insertadas")
def query_data():
    with app.app_context():
        print("\nListado de usuarios y sus publicaciones")
        #obtener todos los registros
        users=User.query.all()
        for user in users:
            print(user)
            for post in user.posts:
                print(post)
def update_data():
    with app.app_context():
        print("\nActualizando una publicacion")
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "Mi primer post de Ricardo - Actualizado"
            db.session.commit()
            print("\nublicacion actualizada")
        else:
            print("\npublicacion no encontrada")
def delete_data():
    #eliminar usuarios y sus aplicaciones
    with app.app_context():
        print("\neliminar usuarios en cascada")
        user = User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("\nUsuario eliminado")
        else:
            print("\nUsuario no encontrado")
if __name__=="__main__":
    #init_db()
    #insert_data()
    #update_data()
    delete_data()
    query_data()