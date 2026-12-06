from flask import Blueprint, render_template
from flask import render_template, jsonify, redirect, url_for, session
from models import db, Usuario, Post, Comentario

get_bp = Blueprint('get', __name__)

#erro 404
@get_bp.errorhandler(404)
def pagina_nao_encontrada(erro):
    return render_template("404.html"), 404


@get_bp.route('/')
def index():
    posts = db.session.query(Post, Usuario.nome)\
        .join(Usuario, Post.usuario_id == Usuario.id)\
        .order_by(Post.data.desc())\
        .all()
    return render_template('index.html', posts=posts)

@get_bp.route("/login")
def login():
    session.pop('usuario_id', None)
    session.pop('logado', None)

    return render_template("login.html")

@get_bp.route("/cadastro")
def cadastro():
    return render_template("cadastro.html")

@get_bp.route("/conta")
def conta():
    if not session.get("logado"):
        return redirect(url_for("get.login"))

    usuario_atual = session.get('usuario_id')
    posts = Post.query.filter_by(usuario_id=usuario_atual).all()

    return render_template("conta.html", posts=posts)

@get_bp.route("/conta/dados")
def buscar_conta():
    usuario_id = session.get("usuario_id")

    usuario = Usuario.query.filter_by(id=usuario_id).first()
    return jsonify({
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email
    })

@get_bp.route("/submeter")
def submeter():
    if not session.get("logado"):
        return redirect(url_for("get.login"))
    return render_template("submeter.html")


@get_bp.route('/post/<int:post_id>', methods=['GET'])
def post(post_id):

    post = Post.query.get_or_404(post_id)
    autor_post = Usuario.query.get(post.usuario_id)
    nome = autor_post.nome

    comentarios = db.session.query(Comentario, Usuario.nome)\
                        .filter_by(post_id=post.id)\
                        .join(Usuario, Comentario.usuario_id == Usuario.id)\
                        .order_by(Comentario.data.desc())\
                        .all() 

    usuario_atual = session.get('usuario_id')

    if usuario_atual == post.usuario_id:
        autor = True
    else:
        autor = False

    usuario_admin = Usuario.query.get(usuario_atual)
    if usuario_admin:
        admin = usuario_admin.admin
    else:
        admin = False

    return render_template('post.html', post=post, nome_autor=nome, autor=autor, comentarios=comentarios, admin=admin)