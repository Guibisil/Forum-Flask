from flask import Blueprint, request, redirect, url_for
from models import db, Post
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_migrate import Migrate
from models import db, Usuario, Post, Comentario
import jinja2
from routes.get import get_bp
import bcrypt

post_bp = Blueprint('post', __name__)


def setar_login(id, nome):
    session['logado'] = True
    session['usuario_id'] = id

    flash(f"Bem-vindo, {nome}!", "ccffcc")


@post_bp.route("/login", methods=['POST'])
def validar_login():

    nome = request.form.get('nome')
    senha = request.form.get('senha')

    usuario = Usuario.query.filter_by(nome=nome).first()

    if usuario and bcrypt.checkpw(senha.encode('utf-8'), usuario.senha.encode('utf-8')):
        setar_login(usuario.id, usuario.nome)
        return redirect(url_for("get.conta"))

    flash(f"Usuário ou Senha incorretos!", "ffcccc")
    return redirect(url_for("get.login"))


@post_bp.route("/cadastro", methods=['POST'])
def validar_cadastro():

    nome = request.form.get('nome')
    senha = request.form.get('senha')
    senha_conf = request.form.get('senha_conf')
    email = request.form.get('email')

    usuario_nome = Usuario.query.filter_by(nome=nome).first()
    usuario_email = Usuario.query.filter_by(email=email).first()

    if usuario_nome:
        flash(f"Nome já está cadastrado!", "ffcccc")
        return redirect(url_for("get.cadastro"))
    elif usuario_email:
        flash(f"Email já está cadastrado!", "ffcccc")
        return redirect(url_for("get.cadastro"))
    elif senha != senha_conf:
        flash(f"Senhas não estão iguais!", "ffcccc")
        return redirect(url_for("get.cadastro"))
    elif nome == '' or email == '' or senha == '':
        flash(f"Preencha todos os campos!", "ffcccc")
        return redirect(url_for("get.cadastro"))

    s = bcrypt.gensalt()
    senha = senha.encode('utf-8')
    senha = bcrypt.hashpw(senha, s).decode('utf-8')

    novo_usuario = Usuario(
        nome=nome,
        senha=senha,
        email=email
    )
    db.session.add(novo_usuario)
    db.session.commit()

    usuario = Usuario.query.filter_by(nome=nome).first()

    setar_login(usuario.id, usuario.nome)
    return redirect(url_for("get.conta"))



@post_bp.route("/conta", methods=["POST"])
def editar_conta():
    usuario_id = session.get("usuario_id")

    novo_nome = request.form.get("nome")
    novo_email = request.form.get("email")

    usuario = db.session.get(Usuario, usuario_id)

    nome_usado = Usuario.query.filter(Usuario.nome == novo_nome, Usuario.id != usuario_id).first()
    email_usado = Usuario.query.filter(Usuario.email == novo_email, Usuario.id != usuario_id).first()

    if nome_usado:
        flash("Esse nome de usuário já está em uso!", "ffcccc")
        return redirect(url_for("get.conta"))

    if email_usado:
        flash("Esse e-mail já está em uso!", "ffcccc")
        return redirect(url_for("get.conta"))

    usuario.nome = novo_nome
    usuario.email = novo_email
    db.session.commit()

    flash("Dados atualizados com sucesso!", "ccffcc")
    return redirect(url_for("get.conta"))



@post_bp.route("/submeter", methods=['POST'])
def novo_trabalho():

    usuario_id = session.get("usuario_id")
    titulo = request.form.get('titulo')
    conteudo = request.form.get('conteudo')

    if not all([titulo, conteudo]):
        flash(f"Todos os campos devem estar preenchidos!", "ffcccc")
        return redirect(url_for("get.submeter"))

    post = Post(
        titulo=titulo,
        conteudo=conteudo,
        usuario_id=usuario_id
    )
    db.session.add(post)
    db.session.commit()

    flash(f"Post feito com sucesso!", "ccffcc")
    return redirect(url_for("get.index"))




@post_bp.route('/post/<int:post_id>', methods=['POST'])
def novo_comentario(post_id):
    conteudo = request.form.get('comentario')
    usuario_id = session.get('usuario_id')

    if not usuario_id:
        return redirect(url_for('get.login'))

    if not conteudo:
        flash("O comentário não pode estar vazio!", "ffcccc")
        return redirect(url_for('get.post', post_id=post_id))

    comentario = Comentario(
        conteudo=conteudo,
        usuario_id=usuario_id,
        post_id=post_id
    )

    db.session.add(comentario)
    db.session.commit()

    return redirect(url_for('get.post', post_id=post_id))


@post_bp.route('/post/deletar/<int:post_id>', methods=['POST'])
def deletar_post(post_id):
    post = Post.query.get_or_404(post_id)
    usuario_id = session.get('usuario_id')

    if not usuario_id or post.usuario_id != usuario_id:
        flash("Você não tem permissão para excluir este post!", "ffcccc")
        return redirect(url_for('get.post', post_id=post_id))

    Comentario.query.filter_by(post_id=post.id).delete()

    db.session.delete(post)
    db.session.commit()

    flash("Post excluído com sucesso!", "ccffcc")
    return redirect(url_for('get.index'))