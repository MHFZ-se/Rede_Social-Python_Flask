from flask import Flask
from flask_socketio import SocketIO
from models.database import db
from controllers import routes, chat
import os
import pymysql
from models.database import *


app = Flask(__name__, template_folder='views')

#trocar dps

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_NAME = 'RedeSocialRadyus'
app.config['DATABASE_NAME'] = DB_NAME

app.config['SQLALCHEMY_DATABASE_URI']= f'mysql://root@localhost/{DB_NAME}'
app.config['SECRET_KEY'] = 'chave_secreta_rede_social'
app.config['SESSION_LIFETIME'] = 3600
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB


# Inicialização do SocketIO
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")
routes.init_app(app)
chat.init_app(socketio)


if __name__ == '__main__':
    connection = pymysql.connect(host='localhost',
                                 user='root',
                                 password='',
                                 charset='utf8mb4',
                                 cursorclass = pymysql.cursors.DictCursor)
    
    try:
        with connection.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
            print("O Banco de Dados foi criado com sucesso!")
    except Exception as error:
        print(f"Erro ao criar o Banco de Dados: {error}")
    finally:
        connection.close()
        
    db.init_app(app=app)
    with app.test_request_context():
        db.create_all()
        db.session.commit()
        
    app.run(debug=True, host='0.0.0.0', port=5000)
