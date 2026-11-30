from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Usuario(db.Model):
 id = db.Column(db.Integer, primary_key=True)
 nome = db.Column(db.String(100), nullable=False)
 email = db.Column(db.String(120), unique=True, nullable=False)
 senha = db.Column(db.String(255), nullable=False)
 rotaFotoDePerfil = db.Column(db.String(255), nullable=True)

def __init__(self, nome, senha, email,rotaFotoDePerfil):
    self.id = id
    self.nome = nome
    self.senha = senha
    self.email = email
    self.rotaFotoDePerfil = rotaFotoDePerfil

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    idAutor = db.Column(db.Integer, nullable=False)
    imagem = db.Column(db.String(255), nullable=False)
    legenda = db.Column(db.String(255), nullable=True)
    data_criacao = db.Column(db.DateTime, nullable=False)

def __init__(self,id,imagem, legenda,data_criacao):
   self.id = id
   self.imagem = imagem
   self.legenda = legenda
   self.data_criacao = data_criacao

class DadosPost:
    id = db.Column(db.Integer, primary_key=True)
    idPost = db.Column(db.Integer, nullable = True)
    idUsuario = db.Column(db.Integer, nullable = True)
    curtidas = id = db.Column(db.Integer, nullable = True)
    reposts = id = db.Column(db.Integer, nullable = True)
def __init__(self,id,idPost,idUsuario,curtidas,reposts):
   self.id = id
   self.idPost = idPost
   self.idUsuario = idUsuario
   self.curtidas = curtidas
   self.reposts = reposts

#  # Relacionamento 1 para N com Post
#  posts = db.relationship('Post', backref='autor', lazy=True)
# class Post(db.Model):
#  id = db.Column(db.Integer, primary_key=True)
#  imagem = db.Column(db.String(255), nullable=False)
#  legenda = db.Column(db.String(255), nullable=True)
#  data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
 
#  # Chave estrangeira
#  usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'),
# nullable=False)
