from flask import render_template, request, redirect, url_for, flash, session, jsonify, send_file
from models.database import *
from markupsafe import Markup
from datetime import datetime
#seguranca
from werkzeug.security import generate_password_hash,check_password_hash
from werkzeug.utils import secure_filename
from io import BytesIO
from flask import send_file
import os
import uuid

def init_app(app):

    @app.before_request# isto é uma função middleware que é executada entre a requisição e a resposta
    def check_auth():
        rotasPermitidas = ["home", "login", "cadastro", "static"]
        # Libera arquivos estáticos
        if request.path.startswith("/static/"):
            return
        # Se a rota atual não requer autenticação
        if request.endpoint in rotasPermitidas:
            # Libera o acesso
            return
        # Se o usuário estiver tentando acessar um rota protegida sem estar autenticado
        if "idLogado" not in session:
            return redirect(url_for("login"))
        
    @app.route('/')
    def home():
        return render_template('index.html')
    

    @app.route('/cadastro', methods=["GET", "POST"])
    def cadastro():
        if request.method == "POST":
            nome = request.form["nome"]
            email = request.form["email"]
            senha = request.form["senha"]
            senha2 = request.form["senha2"]

            if senha == senha2:#senhas iguais
                if Usuario.query.filter_by(email=email).first():#checa se o usuario já existe no banco(ruim)
                    mensagem = flash("Este usuario ja esta cadastrado","danger")
                    return redirect(url_for('cadastro'), mensagem)
                
                #caso não exista o email e o usuario tenha digitado a senha de forma correta:
                novoUsuario = Usuario(
                    nome = nome,
                    email = email,
                    senha = generate_password_hash(senha)
                )
                db.session.add(novoUsuario)
                db.session.commit()
                mensagem = flash("Sua conta foi criada com exito, agora é hora de logar","succsess")
                return redirect(url_for('cadastro'), mensagem)
                
            else:
                mensagem = flash("Certifique-se que digitou as senha de forma igual","danger")
                return redirect(url_for('cadastro'), mensagem)#senhas dif
                
            
            
        return render_template('cadastro.html')
    
    @app.route('/login', methods=["GET", "POST"])
    def login():
        if request.method == "POST":#se ta tentando logar
            email = request.form["email"]
            senha = request.form["senha"]
            usuario = Usuario.query.filter_by(email=email).first()

            if usuario:#checa se o usuario já existe no banco(bom)
                if check_password_hash(usuario.senha, senha):#se senha bater
                    session["idLogado"] = usuario.id
                    session["nomeLogado"] = usuario.nome
                    session["emailLogado"] = usuario.email
                    flash("Voce logou com exito, seja muito bem vindo(a)", "succsess")
                    return redirect(url_for('home'))
                else:#Se senha nao bater
                    flash("Senha ou usuario errados", "danger")
                    return redirect(url_for('login'))

                return
            else:#se o usuario não existir
                flash("Senha ou usuario errados", "danger")
                return redirect(url_for('login'))
            
        return render_template('login.html')
    
    
    @app.route('/chat')#bate papo em tempo real
    def chat():
        return render_template('chat.html')
    

    @app.route('/feed', methods=["GET", "POST"])#apenas vizualização de posts
    def feed():
        posts =  Post.query.filter_by().all()
        return render_template('feed.html', posts = posts)
    
    @app.route('/feed/postar')#envio de imagem, deixar por ultimo, melhor não , o chat parece mais complicado
    def postar():
        
        return render_template("postar.html")
    
    
    @app.route('/excluir')
    def excluirPostagem():
        return

    @app.route('/logout')
    def logout():
        session.clear()

        
        return redirect(url_for('login'))
        
    